from datetime import timedelta

from django.db import transaction

from apps.exercises.models import DailyGoal, ExerciseLog
from apps.users.models import CustomUser

from .models import FamilyStreak


def _family_fully_met_goal_on_date(family, day):
    goal = DailyGoal.objects.filter(family=family, date=day).first()
    if not goal:
        return False
    members = CustomUser.objects.filter(family=family)
    if not members.exists():
        return False
    target = goal.target_minutes
    for member in members:
        log = ExerciseLog.objects.filter(user=member, date=day).first()
        if not log or log.minutes_logged < target:
            return False
    return True


def update_family_streak_after_exercise_log(log):
    family = log.user.family
    if not family:
        return
    day = log.date
    if not _family_fully_met_goal_on_date(family, day):
        return
    with transaction.atomic():
        streak, _ = FamilyStreak.objects.select_for_update().get_or_create(family=family)
        if streak.last_completed_date == day:
            return
        yesterday = day - timedelta(days=1)
        if _family_fully_met_goal_on_date(family, yesterday):
            streak.current_streak += 1
        else:
            streak.current_streak = 1
        streak.last_completed_date = day
        if streak.current_streak > streak.longest_streak:
            streak.longest_streak = streak.current_streak
        streak.save()
