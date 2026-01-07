from rest_framework import serializers
from .models import GameSession, Leaderboard

class GameSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameSession
        fields = ('level', 'game_state', 'score', 'time_played', 'is_completed')

class LeaderboardSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Leaderboard
        fields = ('user_username', 'score', 'rank', 'level', 'date_achieved')