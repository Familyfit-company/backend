from rest_framework.views import APIView

from .models import FamilyStreak
from config.envelope import err, ok


class FamilyStreakView(APIView):
    def get(self, request):
        if not request.user.family_id:
            return err("no family", 400)
        streak, _ = FamilyStreak.objects.get_or_create(family=request.user.family)
        return ok(
            {
                "current_streak": streak.current_streak,
                "longest_streak": streak.longest_streak,
                "last_completed_date": str(streak.last_completed_date)
                if streak.last_completed_date
                else None,
            }
        )
