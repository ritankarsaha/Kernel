from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


COURSE_TYPES = [
    ('warroom_program', 'Warroom Program'),
    ('crypto_course', 'Crypto Course'),
    ('language_course', 'Language Course'),
    ('dsa_course', 'DSA Course'),
]

STATUS = [
    ('pending', 'Pending'),
    ('paid', 'Paid'),
    ('failed', 'Failed'),
    ('refunded', 'Refunded'),
]


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Order',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('course_type', models.CharField(choices=COURSE_TYPES, max_length=30)),
                ('course_id', models.PositiveIntegerField(help_text='PK of the course in its app table')),
                ('course_name', models.CharField(help_text='Snapshot at purchase time', max_length=200)),
                ('amount_inr', models.PositiveIntegerField(help_text='Amount in INR')),
                ('status', models.CharField(choices=STATUS, default='pending', max_length=10)),
                ('razorpay_order_id', models.CharField(blank=True, db_index=True, max_length=100)),
                ('razorpay_payment_id', models.CharField(blank=True, max_length=100)),
                ('razorpay_signature', models.CharField(blank=True, max_length=300)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('paid_at', models.DateTimeField(blank=True, null=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='orders', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='CourseAccess',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('course_type', models.CharField(choices=COURSE_TYPES, max_length=30)),
                ('course_id', models.PositiveIntegerField()),
                ('granted_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='course_accesses', to=settings.AUTH_USER_MODEL)),
                ('order', models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='access', to='payments.order')),
            ],
            options={
                'unique_together': {('user', 'course_type', 'course_id')},
            },
        ),
    ]
