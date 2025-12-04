from django.contrib import admin
from .models import EventLog

@admin.register(EventLog)
class EventLogAdmin(admin.ModelAdmin):  
    list_display = ('employee','event_type','timestamp','device')
    search_fields = ('employee__first_name','employee__last_name','event_type','device__name')
    list_filter = ('event_type','device')
    ordering = ('-timestamp',)
    readonly_fields = ('employee','event_type','timestamp','device')
    
    def has_delete_permission(self, request, obj=None):
        return request.user.is_authenticated and getattr(request.user, 'role', '') in ['admin','superadmin']
    
    def has_change_permission(self, request, obj=None):
        return True  # Event logs are read-only
    
    def has_add_permission(self, request):
        return True  # Event logs cannot be added manually