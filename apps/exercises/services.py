from datetime import date


def _age_on_day(dob, on_day):
    return on_day.year - dob.year - ((on_day.month, on_day.day) < (dob.month, dob.day))


def exercise_suggestions_for_age(age):
    if age < 13:
        return [
            {"title": "Dance party", "minutes": 10, "intensity": "light", "focus": "fun"},
            {"title": "Playground games", "minutes": 15, "intensity": "light", "focus": "fun"},
            {"title": "Family walk", "minutes": 20, "intensity": "light", "focus": "fun"},
        ]
    if age > 60:
        return [
            {"title": "Chair yoga", "minutes": 10, "intensity": "low", "focus": "mobility"},
            {"title": "Gentle stroll", "minutes": 20, "intensity": "low", "focus": "cardio"},
            {"title": "Stretching", "minutes": 15, "intensity": "low", "focus": "flexibility"},
        ]
    return [
        {"title": "Brisk walk", "minutes": 25, "intensity": "moderate", "focus": "cardio"},
        {"title": "Bodyweight circuit", "minutes": 20, "intensity": "moderate", "focus": "strength"},
        {"title": "Bike ride", "minutes": 30, "intensity": "moderate", "focus": "endurance"},
    ]


def suggestions_for_user(user, on_day=None):
    on_day = on_day or date.today()
    age = _age_on_day(user.date_of_birth, on_day)
    return exercise_suggestions_for_age(age)
