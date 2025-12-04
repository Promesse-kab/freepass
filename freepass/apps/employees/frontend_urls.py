# freepass/apps/employees/frontend_urls.py
from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='employees_list.html'), name='employees_web'),
    path('employee/<int:pk>/', TemplateView.as_view(template_name='employees_detail.html'), name='employee_detail'),
    # ✅ Nouvelle page création employé
    path('employee/create/', TemplateView.as_view(template_name='employee_create.html'), name='employee_create'),
    path('scan/',TemplateView.as_view(template_name='nfc_scan.html'),name='employee_scan'),
]
