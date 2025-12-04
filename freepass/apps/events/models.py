from django.db import models
import uuid
from apps.employees.models import Employee
from apps.devices.models import ReaderDevice

class EventLog(models.Model):
    EVENT_TYPES = (('ENTRY','ENTRY'), ('EXIT','EXIT'), ('START','START'), ('END','END'), ('OTHER','OTHER'))
    id = models.AutoField(primary_key=True)
    client_event_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    employee = models.ForeignKey(Employee, null=True, blank=True, on_delete=models.SET_NULL)
    device = models.ForeignKey(ReaderDevice, null=True, blank=True, on_delete=models.SET_NULL)
    method = models.CharField(max_length=32)  # 'nfc' or 'fingerprint'
    event_type = models.CharField(max_length=32, choices=EVENT_TYPES)
    timestamp = models.DateTimeField()
    geo_lat = models.FloatField(null=True, blank=True)
    geo_lon = models.FloatField(null=True, blank=True)
    payload = models.JSONField(blank=True, null=True)
    synced = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
    def __str__(self):
        return f"EventLog {self.id} - {self.event_type} for {self.employee} at {self.timestamp}"