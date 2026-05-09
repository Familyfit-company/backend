from datetime import date

from .models import UserRole


def role_from_date_of_birth(dob, on_day=None):
    on_day = on_day or date.today()
    age = on_day.year - dob.year - ((on_day.month, on_day.day) < (dob.month, dob.day))
    if age < 13:
        return UserRole.CHILD
    if age > 60:
        return UserRole.ELDER
    return UserRole.PARENT
