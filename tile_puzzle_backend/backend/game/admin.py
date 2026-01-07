# game/admin.py
from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from .models import GameSession, Leaderboard

def export_sessions(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=sessions.xlsx'
    wb = Workbook()
    ws = wb.active
    ws.append(['User', 'Level', 'Score', 'Time', 'Completed', 'Date'])
    for s in queryset:
        ws.append([s.user.username, s.level, s.score, s.time_played, s.is_completed, s.created_at])
    wb.save(response)
    return response

@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    actions = [export_sessions]

admin.site.register(Leaderboard)