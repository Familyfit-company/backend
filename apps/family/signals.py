from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.streaks.models import FamilyStreak

from .models import Family


@receiver(post_save, sender=Family)
def ensure_family_streak(sender, instance, created, **kwargs):
    if created:
        FamilyStreak.objects.get_or_create(family=instance)
