from django.db import models
from django.contrib.auth.models import User

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class UserProfile(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True)
    date_of_birth = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.user.username

class Achievement(TimeStampedModel):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='achievements/', blank=True, null=True)

class UserAchievement(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'achievement')

class GameSession(TimeStampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    difficulty = models.IntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')])
    game_state = models.JSONField()
    score = models.IntegerField(default=0)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.difficulty}x{self.difficulty}"

class Friendship(TimeStampedModel):
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')

    class Meta:
        unique_together = ('from_user', 'to_user')

class Leaderboard(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    best_score = models.IntegerField(default=0)
    rank = models.IntegerField(default=0)  # Рассчитывается при запросе
    date_achieved = models.DateTimeField(null=True, blank=True)

class Challenge(TimeStampedModel):  # Для вызовов друзьям
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_challenges')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_challenges')
    difficulty = models.IntegerField(choices=[(3, '3x3'), (4, '4x4'), (5, '5x5')])
    target_score = models.IntegerField()  # Очки, которые нужно побить
    message = models.TextField(blank=True)
    is_accepted = models.BooleanField(default=False)