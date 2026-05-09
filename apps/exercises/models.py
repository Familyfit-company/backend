from django.conf import settings
from django.db import models


class DailyGoal(models.Model):
    family = models.ForeignKey("family.Family", on_delete=models.CASCADE, related_name="daily_goals")
    date = models.DateField()
    target_minutes = models.PositiveIntegerField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="daily_goals_created",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("family", "date"), name="unique_family_daily_goal"),
        ]


class ExerciseLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exercise_logs")
    date = models.DateField()
    minutes_logged = models.PositiveIntegerField()
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "date"), name="unique_user_exercise_log_per_day"),
        ]
