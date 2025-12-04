from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    btn_add = True
    list_display = ('matricule','first_name','last_name','nfc_uid','active','updated_at')
    search_fields = ('matricule','first_name','last_name','nfc_uid')
    list_filter = ('active',)
    ordering = ('-updated_at',)
    readonly_fields = ('created_at','updated_at')
    fieldsets = (
        (None, {
            'fields': ('matricule','first_name','last_name','email','phone','photo','active')
        }),
        ('Biometrics', {
            'fields': ('nfc_uid','fingerprint_template')
        }),
        ('Timestamps', {
            'fields': ('created_at','updated_at')
        }),
    )
    def has_delete_permission(self, request, obj=None):
        return request.user.is_authenticated and getattr(request.user, 'role', '') in ['admin','superadmin']
    def has_change_permission(self, request, obj=None):
        return True
    def has_add_permission(self, request):
        return True
    