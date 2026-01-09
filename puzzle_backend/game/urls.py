from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, ProfileView, LeaderboardView, GameSessionViewSet, FriendListCreateView, FriendDeleteView, ChallengeViewSet

router = DefaultRouter()
router.register(r'sessions', GameSessionViewSet)
router.register(r'challenges', ChallengeViewSet)

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('profile/', ProfileView.as_view()),
    path('leaderboard/', LeaderboardView.as_view()),
    path('friends/', FriendListCreateView.as_view()),
    path('friends/<int:pk>/', FriendDeleteView.as_view()),
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('', include(router.urls)),
]