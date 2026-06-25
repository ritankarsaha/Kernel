from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from .models import Cohort, Batch, Enrollment


class BatchInline(TabularInline):
    model = Batch
    extra = 0
    fields = ['name', 'slug', 'is_active', 'max_students', 'description']
    show_change_link = True
    prepopulated_fields = {'slug': ('name',)}


class EnrollmentInline(TabularInline):
    model = Enrollment
    extra = 0
    fields = ['user', 'is_active', 'enrolled_by', 'payment_reference', 'notes', 'enrolled_at']
    readonly_fields = ['enrolled_at', 'enrolled_by']
    autocomplete_fields = ['user']


@admin.register(Cohort)
class CohortAdmin(ModelAdmin):
    list_display = ['name', 'program', 'batch_count', 'enrolled_count', 'is_active', 'starts_at', 'ends_at']
    list_filter = ['program', 'is_active']
    search_fields = ['name', 'program__display_name']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [BatchInline]

    @admin.display(description='Batches')
    def batch_count(self, obj):
        return obj.batches.filter(is_active=True).count()

    @admin.display(description='Total Enrolled')
    def enrolled_count(self, obj):
        return Enrollment.objects.filter(batch__cohort=obj, is_active=True).count()


@admin.register(Batch)
class BatchAdmin(ModelAdmin):
    list_display = ['name', 'cohort', 'program_name', 'enrolled_count_display', 'max_students', 'is_active']
    list_filter = ['cohort__program', 'cohort', 'is_active']
    search_fields = ['name', 'cohort__name', 'cohort__program__display_name']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [EnrollmentInline]

    @admin.display(description='Program')
    def program_name(self, obj):
        return obj.cohort.program.display_name

    @admin.display(description='Enrolled')
    def enrolled_count_display(self, obj):
        count = obj.enrollments.filter(is_active=True).count()
        if obj.max_students:
            return f'{count} / {obj.max_students}'
        return count


@admin.register(Enrollment)
class EnrollmentAdmin(ModelAdmin):
    list_display = [
        'user_email', 'program_name', 'cohort_name', 'batch_name',
        'payment_reference', 'enrolled_at', 'is_active',
    ]
    list_filter = ['batch__cohort__program', 'batch__cohort', 'is_active']
    search_fields = ['user__email', 'user__first_name', 'user__last_name', 'payment_reference']
    autocomplete_fields = ['user', 'batch']
    readonly_fields = ['enrolled_at', 'enrolled_by']
    list_select_related = ['user', 'batch', 'batch__cohort', 'batch__cohort__program']

    fieldsets = [
        ('Student', {'fields': ['user', 'batch', 'is_active']}),
        ('Payment', {'fields': ['payment_reference', 'notes']}),
        ('Meta', {'fields': ['enrolled_at', 'enrolled_by']}),
    ]

    @admin.display(description='Email')
    def user_email(self, obj):
        return obj.user.email

    @admin.display(description='Program')
    def program_name(self, obj):
        return obj.batch.cohort.program.display_name

    @admin.display(description='Cohort')
    def cohort_name(self, obj):
        return obj.batch.cohort.name

    @admin.display(description='Batch')
    def batch_name(self, obj):
        return obj.batch.name

    def save_model(self, request, obj, form, change):
        if not change:
            obj.enrolled_by = request.user
        obj.full_clean()
        super().save_model(request, obj, form, change)
