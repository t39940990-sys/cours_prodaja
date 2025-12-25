from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from courses.views import CourseViewSet, EnrollmentViewSet
from users.views import UserViewSet
from online__course.views import api_root

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

router = DefaultRouter()
router.register('courses', CourseViewSet)
router.register('enrollments', EnrollmentViewSet)
router.register('users', UserViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/', api_root),
    path('api/', include(router.urls)),

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema')),
]
