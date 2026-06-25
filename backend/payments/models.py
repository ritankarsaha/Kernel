from django.db import models
from django.conf import settings


COURSE_TYPES = [
    ('warroom_program', 'Warroom Program'),
    ('crypto_course', 'Crypto Course'),
    ('language_course', 'Language Course'),
    ('dsa_course', 'DSA Course'),
]


class Order(models.Model):
    STATUS = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders',
    )
    course_type = models.CharField(max_length=30, choices=COURSE_TYPES)
    course_id = models.PositiveIntegerField(help_text='PK of the course in its app table')
    course_name = models.CharField(max_length=200, help_text='Snapshot at purchase time')
    amount_inr = models.PositiveIntegerField(help_text='Amount in INR')
    status = models.CharField(max_length=10, choices=STATUS, default='pending')
    razorpay_order_id = models.CharField(max_length=100, blank=True, db_index=True)
    razorpay_payment_id = models.CharField(max_length=100, blank=True)
    razorpay_signature = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.email} · {self.course_type}:{self.course_id} · {self.status}'

    @property
    def amount_display(self):
        return f'₹{self.amount_inr:,}'


class CourseAccess(models.Model):
    """A user's confirmed access to a paid course — created on payment success."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='course_accesses',
    )
    course_type = models.CharField(max_length=30, choices=COURSE_TYPES)
    course_id = models.PositiveIntegerField()
    order = models.OneToOneField(
        Order, on_delete=models.SET_NULL, null=True, blank=True, related_name='access',
    )
    granted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'course_type', 'course_id']

    def __str__(self):
        return f'{self.user.email} → {self.course_type}:{self.course_id}'
