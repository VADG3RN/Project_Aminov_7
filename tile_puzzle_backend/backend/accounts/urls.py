from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterViewSet, ProfileViewSet

router = DefaultRouter()
router.register('register', RegisterViewSet)
router.register('profile', ProfileViewSet)

urlpatterns = router.urls