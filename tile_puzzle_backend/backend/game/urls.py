from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GameSessionViewSet, LeaderboardViewSet

router = DefaultRouter()
router.register('sessions', GameSessionViewSet)
router.register('leaderboard', LeaderboardViewSet)

urlpatterns = router.urls