from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.streaks.services import update_family_streak_after_exercise_log

from .models import ExerciseLog


@receiver(post_save, sender=ExerciseLog)
def on_exercise_log_saved(sender, instance, **kwargs):
    update_family_streak_after_exercise_log(instance)
