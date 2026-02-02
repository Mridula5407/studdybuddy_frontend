from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import  ProfileViewSet, SubjectViewSet, StudySessionViewSet, RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


router = DefaultRouter()
router.register('subjects', SubjectViewSet, basename='subject')
router.register('sessions', StudySessionViewSet, basename='session')
router.register("profiles", ProfileViewSet, basename="profiles")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/register/', RegisterView.as_view()),
    path('api/login/', TokenObtainPairView.as_view()),
    path('api/refresh/', TokenRefreshView.as_view()),
    path('api/', include(router.urls)),
]
