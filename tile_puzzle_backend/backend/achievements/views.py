from rest_framework import viewsets, permissions
from rest_framework.response import Response
from .models import Achievement, UserAchievement, PushSubscription
from .serializers import UserAchievementSerializer
from .push import send_push

class UserAchievementViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UserAchievementSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = UserAchievement.objects.all()

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

# В signals.py или post_save: отправка push при создании UserAchievement
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=UserAchievement)
def send_achievement_push(sender, instance, created, **kwargs):
    if created:
        subscriptions = PushSubscription.objects.filter(user=instance.user)
        for sub in subscriptions:
            send_push(sub, "Новое достижение!", f"Вы разблокировали: {instance.achievement.name}")