from django.contrib import admin
from .models import Achievement, UserAchievement, PushSubscription
from .push import send_push

@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ('user', 'achievement', 'unlocked_at')
    actions = ['send_push_notification']

    def send_push_notification(self, request, queryset):
        for ua in queryset:
            subscriptions = PushSubscription.objects.filter(user=ua.user)
            for sub in subscriptions:
                send_push(sub, "Админ: Новое достижение!", f"{ua.achievement.name}")
        self.message_user(request, "Push отправлены")

admin.site.register(Achievement)
admin.site.register(PushSubscription)