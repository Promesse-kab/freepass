from django.contrib import admin
from .models import ReaderDevice


@admin.register(ReaderDevice)
class ReaderDeviceAdmin(admin.ModelAdmin):

    # -----------------------------
    #  AFFICHAGE
    # -----------------------------
    list_display = (
        'name',
        'model',
        'kind',
        'location',
        'last_seen',
        'device_uuid',
        'is_active_display',
    )

    search_fields = ('name', 'model', 'location', 'kind')
    list_filter = ('kind', 'location')

    ordering = ('name',)

    # Empêcher modification des champs sensibles
    readonly_fields = ('device_uuid', 'last_seen', 'created_at', 'updated_at')

    # Organisation du formulaire dans l’admin
    fieldsets = (
        ("Informations générales", {
            "fields": ("name", "model", "kind", "location"),
        }),
        ("Statut", {
            "fields": ("is_active", "last_seen"),
        }),
        ("Informations système", {
            "fields": ("device_uuid", "created_at", "updated_at"),
        }),
    )

    # -----------------------------
    #  AFFICHAGE LECTURE-ONLY
    # -----------------------------
    def is_active_display(self, obj):
        return "🟢 Actif" if obj.is_active else "🔴 Inactif"
    is_active_display.short_description = "Statut"
    is_active_display.admin_order_field = "is_active"

    # -----------------------------
    #  PERMISSIONS
    # -----------------------------
    def has_add_permission(self, request):
        # Superadmin + admin peuvent ajouter
        return request.user.is_authenticated and request.user.role in ['admin', 'superadmin']

    def has_change_permission(self, request, obj=None):
        # Seuls admin & superadmin peuvent modifier
        return request.user.is_authenticated and request.user.role in ['admin', 'superadmin']

    def has_delete_permission(self, request, obj=None):
        # Seulement superadmin peut supprimer
        return request.user.is_authenticated and request.user.role == 'superadmin'
