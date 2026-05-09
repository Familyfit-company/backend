from django.apps import AppConfig


class ExercisesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.exercises"
    label = "exercises"

    def ready(self):
        from . import signals  # noqa: F401
