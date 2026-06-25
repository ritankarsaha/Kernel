from rest_framework import serializers
from .models import Cohort, Batch, Enrollment


class BatchSerializer(serializers.ModelSerializer):
    enrolled_count = serializers.ReadOnlyField()

    class Meta:
        model = Batch
        fields = ['id', 'name', 'slug', 'description', 'enrolled_count']


class CohortSerializer(serializers.ModelSerializer):
    batches = BatchSerializer(many=True, read_only=True)

    class Meta:
        model = Cohort
        fields = ['id', 'name', 'slug', 'description', 'starts_at', 'ends_at', 'batches']


class EnrollmentSerializer(serializers.ModelSerializer):
    batch_name = serializers.CharField(source='batch.name', read_only=True)
    cohort_name = serializers.CharField(source='batch.cohort.name', read_only=True)
    cohort_slug = serializers.CharField(source='batch.cohort.slug', read_only=True)
    program_name = serializers.CharField(source='batch.cohort.program.name', read_only=True)
    program_display = serializers.CharField(source='batch.cohort.program.display_name', read_only=True)
    program_color = serializers.CharField(source='batch.cohort.program.color', read_only=True)

    class Meta:
        model = Enrollment
        fields = [
            'id', 'batch_name', 'cohort_name', 'cohort_slug',
            'program_name', 'program_display', 'program_color',
            'enrolled_at', 'is_active',
        ]
