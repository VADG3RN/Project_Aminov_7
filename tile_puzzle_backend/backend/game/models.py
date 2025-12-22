from django.db import models
from django.contrib.auth.models import User
import datetime

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class GameSession(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='game_sessions')
    level = models.PositiveSmallIntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')])
    game_state = models.JSONField()
    score = models.IntegerField(default=0)
    time_played = models.PositiveIntegerField(default=0)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user} - {self.level}x{self.level}"

class Leaderboard(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.IntegerField()
    level = models.PositiveSmallIntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')])
    date_achieved = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-score', '-date_achieved']
        unique_together = ('user', 'level')

class DailyChallenge(TimeStampedModel):
    date = models.DateField(default=datetime.date.today, unique=True)
    description = models.CharField(max_length=200, default="Набери как можно больше очков!")
    target_score = models.IntegerField(default=5000)
    level = models.PositiveSmallIntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')], null=True, blank=True)
    
class DailyChallengeCompletion(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    challenge = models.ForeignKey(DailyChallenge, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'challenge')

    def __str__(self):
        return f"{self.user} завершил задание {self.challenge.date}"