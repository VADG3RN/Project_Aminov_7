from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from import_export import resources, fields
from import_export.admin import ImportExportModelAdmin, ExportActionMixin
from import_export.widgets import ForeignKeyWidget
from .models import (
    UserProfile, Achievement, UserAchievement, GameSession,
    Friendship, Leaderboard, Challenge
)

# Inline для профиля в User admin
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Профиль"

# Inline для достижений в User admin (ручное назначение)
class UserAchievementInline(admin.TabularInline):
    model = UserAchievement
    extra = 1
    verbose_name = "Достижение"
    verbose_name_plural = "Достижения"

# Inline для сессий в User admin
class GameSessionInline(admin.TabularInline):
    model = GameSession
    extra = 0
    fields = ('difficulty', 'score', 'is_completed', 'updated_at')
    readonly_fields = ('updated_at',)

# Кастомный User admin с инлайнами
class UserAdmin(BaseUserAdmin, ExportActionMixin):
    inlines = (UserProfileInline, UserAchievementInline, GameSessionInline)
    list_display = ('username', 'email', 'is_staff', 'date_joined')
    actions = ['export_admin_action']  # Экспорт выбранных пользователей

admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# Ресурс для экспорта сессий (расширенный, с выбором полей в UI)
class GameSessionResource(resources.ModelResource):
    player = fields.Field(
        attribute='user__username',
        column_name='Игрок'
    )
    difficulty = fields.Field(column_name='Сложность')
    score = fields.Field(column_name='Очки')
    is_completed = fields.Field(column_name='Завершена')
    time_played = fields.Field(column_name='Время игры (сек)')
    created_at = fields.Field(column_name='Создано')
    updated_at = fields.Field(column_name='Обновлено')

    class Meta:
        model = GameSession
        fields = ('player', 'difficulty', 'score', 'is_completed', 'time_played', 'created_at', 'updated_at')
        export_order = fields

    def dehydrate_time_played(self, obj):
        if obj.time_played:
            return obj.time_played.total_seconds()
        return ''

class GameSessionAdmin(ImportExportModelAdmin):
    resource_class = GameSessionResource
    list_display = ('player', 'difficulty', 'score', 'is_completed', 'time_played_display', 'updated_at')
    list_filter = ('difficulty', 'is_completed', 'updated_at')
    search_fields = ('user__username',)
    readonly_fields = ('time_played', 'created_at', 'updated_at')

    def player(self, obj):
        return obj.user.username

    def time_played_display(self, obj):
        if obj.time_played:
            return str(obj.time_played)
        return '-'
    time_played_display.short_description = 'Время игры'

admin.site.register(GameSession, GameSessionAdmin)

# Простая регистрация остальных моделей
@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ('user', 'achievement')
    list_filter = ('achievement',)
    search_fields = ('user__username', 'achievement__name')

@admin.register(Friendship)
class FriendshipAdmin(admin.ModelAdmin):
    list_display = ('from_user', 'to_user', 'created_at')
    search_fields = ('from_user__username', 'to_user__username')

@admin.register(Leaderboard)
class LeaderboardAdmin(admin.ModelAdmin):
    list_display = ('user', 'best_score', 'date_achieved')
    search_fields = ('user__username',)

@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('from_user', 'to_user', 'difficulty', 'target_score', 'is_accepted', 'is_completed')
    list_filter = ('difficulty', 'is_accepted', 'is_completed')
    search_fields = ('from_user__username', 'to_user__username')