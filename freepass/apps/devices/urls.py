# freepass/apps/devices/urls.py
from rest_framework.routers import DefaultRouter
from .views import DeviceViewSet
from django.urls import path, include

router = DefaultRouter()
router.register('', DeviceViewSet, basename='devices')

urlpatterns = [path('devices', include(router.urls))]
