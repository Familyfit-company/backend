import secrets

from django.conf import settings
from django.db import models


def generate_invite_code():
    return secrets.token_hex(4).upper()


class Family(models.Model):
    name = models.CharField(max_length=120)
    invite_code = models.CharField(max_length=8, unique=True, editable=False)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="families_created",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.invite_code:
            self.invite_code = generate_invite_code()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
