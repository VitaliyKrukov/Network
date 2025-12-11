from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Минимальная конфигурация Swagger
schema_view = get_schema_view(
    openapi.Info(
        title="Electronics Network API",
        default_version='v1',
        description="API для управления сетью продажи электроники",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Админка
    path('admin/', admin.site.urls),

    # API аутентификация
    path('api-auth/', include('rest_framework.urls')),

    # Основное API
    path('api/', include('network.urls')),

    # Swagger UI - самая простая версия
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),

    # ReDoc - альтернативный вид
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0)),

    # JSON схема
    path('swagger.json', schema_view.without_ui(cache_timeout=0)),
]