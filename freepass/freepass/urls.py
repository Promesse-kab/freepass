# freepass/freepass/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from apps.accounts.views import CurrentUserProfileView

urlpatterns = [
    path('admin/', admin.site.urls),

    # API
    path('api/auth/', include('apps.accounts.urls')),
    path('', include('apps.employees.frontend_urls')),
    path('auth/', include('apps.accounts.frontend_urls')),

    # 🌟 Route directe
    path('profile/', CurrentUserProfileView.as_view(), name='profile'),

    path('api/employees/', include('apps.employees.urls')),
    path('api/devices/', include('apps.devices.urls')),
    path('api/events/', include('apps.events.urls')),
    path('api/sync/', include('apps.sync.urls')),
    path('', include('apps.employees.frontend_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
