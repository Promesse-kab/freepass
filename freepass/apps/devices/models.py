# freepass/apps/devices/models.py
from django.db import models
import uuid

class ReaderDevice(models.Model):
    device_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(max_length=120)
    model = models.CharField(max_length=120, blank=True)
    kind = models.CharField(max_length=32, choices=(('nfc','NFC'),('fingerprint','FINGERPRINT')))
    location = models.CharField(max_length=120, blank=True)
    last_seen = models.DateTimeField(blank=True, null=True)
    metadata = models.JSONField(blank=True, null=True)

    # 👉 AJOUT
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.kind})"

    class Meta:
        ordering = ['name']
