from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserAchievementViewSet

router = DefaultRouter()
router.register('', UserAchievementViewSet)

urlpatterns = router.urls