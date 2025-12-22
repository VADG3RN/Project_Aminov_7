from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import date
from .models import GameSession, Leaderboard, DailyChallenge, DailyChallengeCompletion
from .serializers import GameSessionSerializer, LeaderboardSerializer, DailyChallengeSerializer

class GameSessionViewSet(viewsets.ModelViewSet):
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    queryset = GameSession.objects.all()  # Обязательно для роутера!

    def get_queryset(self):
        return GameSession.objects.filter(user=self.request.user).order_by('-updated_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def latest(self, request):
        session = self.get_queryset().first()
        if session:
            return Response(GameSessionSerializer(session).data)
        return Response({"detail": "Нет сохранённых игр"}, status=404)

    # Автоматическая обработка завершения игры и лидерборда
    def perform_update(self, serializer):
        instance = serializer.save()
        if instance.is_completed and not Leaderboard.objects.filter(user=instance.user, level=instance.level).exists():
            Leaderboard.objects.create(
                user=instance.user,
                score=instance.score,
                level=instance.level
            )

class LeaderboardViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Leaderboard.objects.all()
    serializer_class = LeaderboardSerializer
    permission_classes = [permissions.AllowAny]
    filterset_fields = ['level']
    ordering_fields = ['score', 'date_achieved']
    ordering = ['-score']

class DailyChallengeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = DailyChallengeSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = DailyChallenge.objects.all()

    def get_queryset(self):
        today = date.today()
        challenge, created = DailyChallenge.objects.get_or_create(
            date=today,
            defaults={
                'description': 'Собери пазл и набери максимум очков!',
                'target_score': 8000,
                'level': None  # для всех уровней
            }
        )
        return DailyChallenge.objects.filter(date=today)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True, context={'request': request})
        return Response(serializer.data[0] if serializer.data else {})