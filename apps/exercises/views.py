from django.utils import timezone
from rest_framework.views import APIView

from apps.users.models import UserRole
from config.envelope import err, ok

from .models import DailyGoal, ExerciseLog
from .services import suggestions_for_user


class SuggestionsView(APIView):
    def get(self, request):
        return ok(suggestions_for_user(request.user))


class SetGoalView(APIView):
    def post(self, request):
        if request.user.role != UserRole.PARENT:
            return err("only a parent can set the daily goal", 403)
        if not request.user.family_id:
            return err("no family", 400)
        raw = request.data.get("target_minutes")
        try:
            target = int(raw)
        except (TypeError, ValueError):
            return err("target_minutes must be a positive integer", 400)
        if target <= 0:
            return err("target_minutes must be a positive integer", 400)
        today = timezone.localdate()
        goal, _ = DailyGoal.objects.update_or_create(
            family=request.user.family,
            date=today,
            defaults={"target_minutes": target, "created_by": request.user},
        )
        return ok({"date": str(goal.date), "target_minutes": goal.target_minutes})


class LogExerciseView(APIView):
    def post(self, request):
        if not request.user.family_id:
            return err("no family", 400)
        raw = request.data.get("minutes_logged")
        try:
            minutes = int(raw)
        except (TypeError, ValueError):
            return err("minutes_logged must be a non-negative integer", 400)
        if minutes < 0:
            return err("minutes_logged must be a non-negative integer", 400)
        notes = request.data.get("notes") or ""
        if not isinstance(notes, str):
            return err("notes must be text", 400)
        today = timezone.localdate()
        log, _ = ExerciseLog.objects.update_or_create(
            user=request.user,
            date=today,
            defaults={"minutes_logged": minutes, "notes": notes.strip()},
        )
        return ok(
            {
                "date": str(log.date),
                "minutes_logged": log.minutes_logged,
                "notes": log.notes,
            }
        )


class TodayLogView(APIView):
    def get(self, request):
        today = timezone.localdate()
        log = ExerciseLog.objects.filter(user=request.user, date=today).first()
        if not log:
            return ok(None)
        return ok(
            {
                "date": str(log.date),
                "minutes_logged": log.minutes_logged,
                "notes": log.notes,
            }
        )
