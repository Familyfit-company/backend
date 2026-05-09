from django.contrib import admin

from .models import FamilyStreak


@admin.register(FamilyStreak)
class FamilyStreakAdmin(admin.ModelAdmin):
    list_display = ("family", "current_streak", "longest_streak", "last_completed_date")
