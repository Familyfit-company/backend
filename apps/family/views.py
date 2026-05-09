from django.utils import timezone
from rest_framework.views import APIView

from apps.exercises.models import DailyGoal, ExerciseLog
from apps.streaks.models import FamilyStreak
from apps.users.models import CustomUser, UserRole
from config.envelope import err, ok

from .models import Family


class CreateFamilyView(APIView):
    def post(self, request):
        if request.user.role != UserRole.PARENT:
            return err("only a parent account can create a family", 403)
        if request.user.family_id:
            return err("already in a family", 400)
        name = (request.data.get("name") or "").strip()
        if not name:
            return err("name is required", 400)
        family = Family.objects.create(name=name, created_by=request.user)
        request.user.family = family
        request.user.save(update_fields=["family"])
        return ok(
            {
                "id": family.id,
                "name": family.name,
                "invite_code": family.invite_code,
            }
        )


class JoinFamilyView(APIView):
    def post(self, request):
        if request.user.family_id:
            return err("already in a family", 400)
        code = (request.data.get("invite_code") or "").strip().upper()
        if len(code) != 8:
            return err("invalid invite code", 400)
        family = Family.objects.filter(invite_code=code).first()
        if not family:
            return err("invalid invite code", 400)
        request.user.family = family
        request.user.save(update_fields=["family"])
        return ok({"id": family.id, "name": family.name, "invite_code": family.invite_code})


class FamilyDashboardView(APIView):
    def get(self, request):
        if not request.user.family_id:
            return err("no family", 400)
        family = request.user.family
        today = timezone.localdate()
        goal = DailyGoal.objects.filter(family=family, date=today).first()
        streak, _ = FamilyStreak.objects.get_or_create(family=family)
        members = CustomUser.objects.filter(family=family).order_by("name")
        target = goal.target_minutes if goal else None
        member_rows = []
        for member in members:
            log = ExerciseLog.objects.filter(user=member, date=today).first()
            minutes = log.minutes_logged if log else 0
            done = bool(goal and log and log.minutes_logged >= goal.target_minutes)
            member_rows.append(
                {
                    "id": member.id,
                    "name": member.name,
                    "role": member.role,
                    "minutes_logged": minutes,
                    "met_goal": done,
                }
            )
        return ok(
            {
                "family": {"id": family.id, "name": family.name, "invite_code": family.invite_code},
                "today": str(today),
                "goal": (
                    {
                        "date": str(goal.date),
                        "target_minutes": goal.target_minutes,
                    }
                    if goal
                    else None
                ),
                "target_minutes": target,
                "members": member_rows,
                "streak": {
                    "current": streak.current_streak,
                    "longest": streak.longest_streak,
                    "last_completed_date": str(streak.last_completed_date)
                    if streak.last_completed_date
                    else None,
                },
            }
        )
