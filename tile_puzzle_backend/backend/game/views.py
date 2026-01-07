from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Max, Window
from django.db.models.functions import RowNumber
from .models import GameSession, Leaderboard
from .serializers import GameSessionSerializer, LeaderboardSerializer

class GameSessionViewSet(viewsets.ModelViewSet):
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = GameSession.objects.all()

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def last(self, request):
        last = self.get_queryset().order_by('-updated_at').first()
        if last:
            return Response(self.get_serializer(last).data)
        return Response(status=404)

class LeaderboardViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = LeaderboardSerializer
    permission_classes = [permissions.AllowAny]
    queryset = Leaderboard.objects.annotate(
        rank=Window(expression=RowNumber(), partition_by='level', order_by='-score')
    ).order_by('level', '-score')

    filterset_fields = ['level']
    ordering_fields = ['date_achieved']