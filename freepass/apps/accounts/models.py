# freepass/apps/accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('superadmin','Super Admin'),
        ('admin','Admin'),
        ('manager','Manager'),
        ('agent','Agent'),
        ('technician','Technician'),
    )
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, default='agent')

    def __str__(self):
        return f"{self.username} ({self.role})"
