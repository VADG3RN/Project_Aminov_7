from django.db import models
from django.contrib.auth.models import User
from game.models import TimeStampedModel

class Achievement(TimeStampedModel):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='🏆')
    required_score = models.IntegerField(default=0)

class UserAchievement(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'achievement')