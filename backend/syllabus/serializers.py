from rest_framework import serializers
from .models import SyllabusPhase, SyllabusWeek, SyllabusSession


class SyllabusSessionSerializer(serializers.ModelSerializer):
    session_type_display = serializers.CharField(source='get_session_type_display', read_only=True)

    class Meta:
        model = SyllabusSession
        fields = ['id', 'session_type', 'session_type_display', 'title', 'content_markdown', 'order']


class SyllabusWeekSerializer(serializers.ModelSerializer):
    sessions = SyllabusSessionSerializer(many=True, read_only=True)

    class Meta:
        model = SyllabusWeek
        fields = ['id', 'number', 'title', 'date_start', 'date_end', 'sessions']


class SyllabusPhaseSerializer(serializers.ModelSerializer):
    weeks = SyllabusWeekSerializer(many=True, read_only=True)

    class Meta:
        model = SyllabusPhase
        fields = ['id', 'number', 'name', 'theme', 'start_week', 'end_week', 'start_date', 'end_date', 'weeks']
