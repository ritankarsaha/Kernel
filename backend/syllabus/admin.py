from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline, StackedInline
from .models import SyllabusPhase, SyllabusWeek, SyllabusSession


class SyllabusSessionInline(TabularInline):
    model = SyllabusSession
    extra = 0
    fields = ['order', 'session_type', 'title', 'content_markdown']


class SyllabusWeekInline(TabularInline):
    model = SyllabusWeek
    extra = 0
    fields = ['number', 'title', 'date_start', 'date_end']
    show_change_link = True


@admin.register(SyllabusPhase)
class SyllabusPhaseAdmin(ModelAdmin):
    list_display = ['number', 'name', 'start_week', 'end_week', 'start_date', 'end_date']
    ordering = ['number']
    inlines = [SyllabusWeekInline]


@admin.register(SyllabusWeek)
class SyllabusWeekAdmin(ModelAdmin):
    list_display = ['number', 'title', 'phase', 'date_start', 'date_end']
    list_filter = ['phase']
    ordering = ['number']
    inlines = [SyllabusSessionInline]


@admin.register(SyllabusSession)
class SyllabusSessionAdmin(ModelAdmin):
    list_display = ['__str__', 'session_type', 'order']
    list_filter = ['session_type', 'week__phase']
    ordering = ['week__number', 'order']
