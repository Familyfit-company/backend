from django.contrib import admin
from django.urls import path

from apps.exercises.views import LogExerciseView, SetGoalView, SuggestionsView, TodayLogView
from apps.family.views import CreateFamilyView, FamilyDashboardView, JoinFamilyView
from apps.streaks.views import FamilyStreakView
from apps.users.views import (
    EnvelopeTokenObtainPairView,
    EnvelopeTokenRefreshView,
    MeView,
    RegisterView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/register/", RegisterView.as_view()),
    path("api/auth/login/", EnvelopeTokenObtainPairView.as_view()),
    path("api/auth/token/refresh/", EnvelopeTokenRefreshView.as_view()),
    path("api/auth/me/", MeView.as_view()),
    path("api/family/create/", CreateFamilyView.as_view()),
    path("api/family/join/", JoinFamilyView.as_view()),
    path("api/family/dashboard/", FamilyDashboardView.as_view()),
    path("api/exercises/suggestions/", SuggestionsView.as_view()),
    path("api/exercises/goal/", SetGoalView.as_view()),
    path("api/exercises/log/today/", TodayLogView.as_view()),
    path("api/exercises/log/", LogExerciseView.as_view()),
    path("api/streaks/family/", FamilyStreakView.as_view()),
]
