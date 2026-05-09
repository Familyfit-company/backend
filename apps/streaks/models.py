from django.db import models


class FamilyStreak(models.Model):
    family = models.OneToOneField("family.Family", on_delete=models.CASCADE, related_name="streak")
    current_streak = models.PositiveIntegerField(default=0)
    longest_streak = models.PositiveIntegerField(default=0)
    last_completed_date = models.DateField(null=True, blank=True)
