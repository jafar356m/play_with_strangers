"""
URL Configuration for football_app project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.authentication.urls')),
    path('api/turfs/', include('apps.turfs.urls')),
    path('api/matches/', include('apps.matches.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/ratings/', include('apps.ratings.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
