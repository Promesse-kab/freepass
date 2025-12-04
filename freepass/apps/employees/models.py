# freepass/apps/employees/models.py
from django.db import models
import uuid

class Employee(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    matricule = models.CharField(max_length=64, unique=True)
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    nfc_uid = models.CharField(max_length=128, blank=True, null=True, unique=True)
    fingerprint_template = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to='employees/photos/', blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.matricule} - {self.first_name} {self.last_name}"
    class Meta:
        ordering = ['last_name', 'first_name']