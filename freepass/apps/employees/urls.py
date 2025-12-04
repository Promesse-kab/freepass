# freepass/apps/employees/urls.py
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet
from django.urls import path, include

router = DefaultRouter()
router.register('api', EmployeeViewSet, basename='employees')
router.register('', EmployeeViewSet)


urlpatterns = [
    path('', include(router.urls)),
]
