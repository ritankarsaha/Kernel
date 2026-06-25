from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='SyllabusPhase',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('number', models.PositiveSmallIntegerField(unique=True)),
                ('name', models.CharField(max_length=100)),
                ('theme', models.CharField(blank=True, max_length=300)),
                ('start_week', models.PositiveSmallIntegerField()),
                ('end_week', models.PositiveSmallIntegerField()),
                ('start_date', models.DateField(blank=True, null=True)),
                ('end_date', models.DateField(blank=True, null=True)),
            ],
            options={
                'ordering': ['number'],
            },
        ),
        migrations.CreateModel(
            name='SyllabusWeek',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('number', models.PositiveSmallIntegerField(unique=True)),
                ('title', models.CharField(max_length=200)),
                ('date_start', models.DateField(blank=True, null=True)),
                ('date_end', models.DateField(blank=True, null=True)),
                ('phase', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='weeks', to='syllabus.syllabusphase')),
            ],
            options={
                'ordering': ['number'],
            },
        ),
        migrations.CreateModel(
            name='SyllabusSession',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('session_type', models.CharField(choices=[('theory', 'Theory'), ('live_coding', 'Live Coding'), ('pr_workshop', 'PR Workshop'), ('mentor_comms', 'Mentor Comms'), ('proposal_review', 'Proposal Review'), ('tips_tricks', 'Tips & Tricks'), ('guest_talk', 'Guest Talk'), ('assignment', 'Assignment'), ('sprint', 'Sprint')], max_length=20)),
                ('title', models.CharField(max_length=300)),
                ('content_markdown', models.TextField(blank=True)),
                ('order', models.PositiveSmallIntegerField(default=0)),
                ('week', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sessions', to='syllabus.syllabusweek')),
            ],
            options={
                'ordering': ['order'],
            },
        ),
    ]
