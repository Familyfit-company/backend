from django.contrib import admin

from .models import DailyGoal, ExerciseLog


@admin.register(DailyGoal)
class DailyGoalAdmin(admin.ModelAdmin):
    list_display = ("family", "date", "target_minutes", "created_by")


@admin.register(ExerciseLog)
class ExerciseLogAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "minutes_logged")
