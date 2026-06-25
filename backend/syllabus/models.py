from django.db import models


class SyllabusPhase(models.Model):
    number = models.PositiveSmallIntegerField(unique=True)
    name = models.CharField(max_length=100)
    theme = models.CharField(max_length=300, blank=True)
    start_week = models.PositiveSmallIntegerField()
    end_week = models.PositiveSmallIntegerField()
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['number']

    def __str__(self) -> str:
        return f'Phase {self.number} — {self.name}'


class SyllabusWeek(models.Model):
    phase = models.ForeignKey(SyllabusPhase, on_delete=models.CASCADE, related_name='weeks')
    number = models.PositiveSmallIntegerField(unique=True)
    title = models.CharField(max_length=200)
    date_start = models.DateField(null=True, blank=True)
    date_end = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['number']

    def __str__(self) -> str:
        return f'Week {self.number} — {self.title}'


class SyllabusSession(models.Model):
    SESSION_TYPES = [
        ('theory', 'Theory'),
        ('live_coding', 'Live Coding'),
        ('pr_workshop', 'PR Workshop'),
        ('mentor_comms', 'Mentor Comms'),
        ('proposal_review', 'Proposal Review'),
        ('tips_tricks', 'Tips & Tricks'),
        ('guest_talk', 'Guest Talk'),
        ('assignment', 'Assignment'),
        ('sprint', 'Sprint'),
    ]

    week = models.ForeignKey(SyllabusWeek, on_delete=models.CASCADE, related_name='sessions')
    session_type = models.CharField(max_length=20, choices=SESSION_TYPES)
    title = models.CharField(max_length=300)
    content_markdown = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self) -> str:
        return f'Week {self.week.number} · {self.get_session_type_display()} · {self.title}'
