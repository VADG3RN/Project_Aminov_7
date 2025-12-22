from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from .models import GameSession, Leaderboard, DailyChallenge, DailyChallengeCompletion

def export_sessions_xlsx(modeladmin, request, queryset):
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="game_sessions.xlsx"'
    wb = Workbook()
    ws = wb.active
    ws.title = "Сессии"

    columns = ['Игрок', 'Уровень', 'Очки', 'Время (сек)', 'Завершена', 'Создано']
    ws.append(columns)

    for s in queryset:
        ws.append([
            s.user.username,
            f"{s.level}x{s.level}",
            s.score,
            s.time_played,
            'Да' if s.is_completed else 'Нет',
            s.created_at.strftime('%d.%m.%Y %H:%M')
        ])

    wb.save(response)
    return response
export_sessions_xlsx.short_description = "Экспорт в XLSX"

@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    list_display = ('user', 'level', 'score', 'time_played', 'is_completed', 'updated_at')
    list_filter = ('level', 'is_completed', 'created_at')
    search_fields = ('user__username',)
    actions = [export_sessions_xlsx]

admin.site.register(Leaderboard)
admin.site.register(DailyChallenge)
admin.site.register(DailyChallengeCompletion)