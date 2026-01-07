from django.db import models
from django.contrib.auth.models import User

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class GameSession(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='game_sessions')
    level = models.PositiveSmallIntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')])
    game_state = models.JSONField()  # {'tiles': [...], 'emptyIndex': int, 'moves': int}
    score = models.IntegerField(default=0)
    time_played = models.PositiveIntegerField(default=0)  # секунды
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.level}x{self.level}"

class Leaderboard(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.IntegerField()
    rank = models.IntegerField(default=0)  # Вычисляется динамически
    level = models.PositiveSmallIntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')])
    date_achieved = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-score', 'date_achieved']
        unique_together = ('user', 'level')

    def __str__(self):
        return f"{self.user.username} - {self.score} ({self.level}x{self.level})"