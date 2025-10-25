"""
URL configuration for the School Management System backend.

Routes API endpoints under the /api/v1/ namespace and serves the
interactive Swagger documentation at /api/docs/. Static and media
files are served in development only.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny

# Import routers from each app
from core.urls import router as core_router
from people.urls import router as people_router
from school.urls import router as school_router
from finance.urls import router as finance_router
from visits.urls import router as visits_router
from evaluations.urls import router as evaluations_router
from dividends.urls import router as dividends_router
from notifications.urls import router as notifications_router


# Create a root router and extend it with app routers
api_router = routers.DefaultRouter()
for r in [core_router, people_router, school_router, finance_router,
          visits_router, evaluations_router, dividends_router, notifications_router]:
    for prefix, viewset, basename in r.registry:
        api_router.register(prefix, viewset, basename=basename)

# Swagger schema view
schema_view = get_schema_view(
    openapi.Info(
        title="School Management API",
        default_version='v1',
        description="API documentation for the School Management System.",
    ),
    public=True,
    permission_classes=[AllowAny],
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include(api_router.urls)),
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

# Serve media in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)