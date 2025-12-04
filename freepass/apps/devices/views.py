# freepass/apps/devices/views.py
from rest_framework import viewsets, permissions
from .models import ReaderDevice
from .serializers import ReaderDeviceSerializer

class DeviceViewSet(viewsets.ModelViewSet):
    queryset = ReaderDevice.objects.all()
    serializer_class = ReaderDeviceSerializer
    permission_classes = [permissions.IsAuthenticated]
