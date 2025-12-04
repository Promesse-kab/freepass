# freepass/apps/devices/serializers.py
from rest_framework import serializers
from .models import ReaderDevice

class ReaderDeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReaderDevice
        fields = '__all__'
        read_only_fields = ('device_uuid',)

