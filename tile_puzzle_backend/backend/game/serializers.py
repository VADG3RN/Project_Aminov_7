from rest_framework import serializers
from .models import GameSession, Leaderboard, DailyChallenge, DailyChallengeCompletion

class GameSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameSession
        fields = '__all__'
        read_only_fields = ('user', 'created_at', 'updated_at')

class LeaderboardSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Leaderboard
        fields = ('username', 'score', 'level', 'date_achieved')

class DailyChallengeSerializer(serializers.ModelSerializer):
    completed = serializers.SerializerMethodField()

    class Meta:
        model = DailyChallenge
        fields = ('date', 'description', 'target_score', 'level', 'completed')

    def get_completed(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return DailyChallengeCompletion.objects.filter(
                user=request.user, challenge=obj
            ).exists()
        return False