from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AchievementsViewSet

router = DefaultRouter()
router.register(r'', AchievementsViewSet, basename='achievement')

urlpatterns = [
    path('', include(router.urls)),
]