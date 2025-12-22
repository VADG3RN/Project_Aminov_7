from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GameSessionViewSet, LeaderboardViewSet, DailyChallengeViewSet

router = DefaultRouter()
router.register(r'sessions', GameSessionViewSet, basename='gamesession')
router.register(r'leaderboard', LeaderboardViewSet, basename='leaderboard')
router.register(r'daily', DailyChallengeViewSet, basename='dailychallenge')

urlpatterns = [
    path('', include(router.urls)),
]