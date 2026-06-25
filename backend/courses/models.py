from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class Cohort(models.Model):
    """A specific run/intake of a warroom Program (e.g. "GSOC 2025 Cohort")."""
    program = models.ForeignKey(
        'warroom.Program',
        on_delete=models.CASCADE,
        related_name='cohorts',
    )
    name = models.CharField(max_length=200, help_text="e.g. '2025 Cohort', 'Jan 2026 Intake'")
    slug = models.SlugField()
    description = models.TextField(blank=True)
    starts_at = models.DateTimeField(null=True, blank=True)
    ends_at = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('program', 'slug')]
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.program.display_name} — {self.name}'


class Batch(models.Model):
    """A sub-group within a cohort (e.g. "Batch A1", "Batch A2")."""
    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name='batches')
    name = models.CharField(max_length=100, help_text="e.g. 'Batch A1', 'Batch A2'")
    slug = models.SlugField()
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    max_students = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('cohort', 'slug')]
        ordering = ['name']

    def __str__(self) -> str:
        return f'{self.cohort} — {self.name}'

    @property
    def enrolled_count(self) -> int:
        return self.enrollments.filter(is_active=True).count()


class Enrollment(models.Model):
    """Manual enrollment: admin adds a user to a batch after payment."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    enrolled_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='enrollments_created',
        help_text='Admin who created this enrollment',
    )
    payment_reference = models.CharField(
        max_length=300, blank=True,
        help_text='Payment ID, transaction ref, or any payment identifier',
    )
    notes = models.TextField(blank=True, help_text='Internal admin notes')
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = [('user', 'batch')]
        ordering = ['-enrolled_at']

    def __str__(self) -> str:
        return f'{self.user.email} → {self.batch}'

    def clean(self):
        if not self.batch_id:
            return
        cohort = self.batch.cohort
        conflict = (
            Enrollment.objects
            .filter(user=self.user, batch__cohort=cohort, is_active=True)
            .exclude(pk=self.pk)
        )
        if conflict.exists():
            raise ValidationError(
                f"'{self.user.email}' is already enrolled in a batch for "
                f"cohort '{cohort}'. A user can only be in one batch per cohort."
            )
