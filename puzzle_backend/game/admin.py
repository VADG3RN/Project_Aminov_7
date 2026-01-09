from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import UserProfile, Achievement, UserAchievement, GameSession, Friendship

class GameSessionResource(resources.ModelResource):
    player = resources.Field(attribute='user__username', column_name='Игрок')

    class Meta:
        model = GameSession
        fields = ('player', 'difficulty', 'score', 'is_completed', 'created_at', 'updated_at')

class GameSessionAdmin(ImportExportModelAdmin):
    resource_class = GameSessionResource
    list_display = ('user', 'difficulty', 'score', 'is_completed', 'updated_at')
    search_fields = ('user__username',)

admin.site.register(UserProfile)
admin.site.register(Achievement)
admin.site.register(UserAchievement)
admin.site.register(GameSession, GameSessionAdmin)
admin.site.register(Friendship)