from django.urls import path
from app.settings.views import (
    HelloAPIView,
    PublicSettingsListAPIView,
    PublicSettingsDetailAPIView,
    AdminSettingsListAPIView,
    AdminSettingsDetailAPIView
)

urlpatterns = [
    path("", HelloAPIView.as_view(), name='hello'),
    
    # Public API endpoints
    path("public/settings/", PublicSettingsListAPIView.as_view(), name='public-settings-list'),
    path("public/settings/<str:key>/", PublicSettingsDetailAPIView.as_view(), name='public-settings-detail'),
    
    # Admin API endpoints
    path("admin/settings/", AdminSettingsListAPIView.as_view(), name='admin-settings-list'),
    path("admin/settings/<int:pk>/", AdminSettingsDetailAPIView.as_view(), name='admin-settings-detail'),
]
