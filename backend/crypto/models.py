import re
from django.db import models
from django.conf import settings


class CryptoCourse(models.Model):
    name = models.SlugField(unique=True, help_text="e.g. 'bitcoin-learning'")
    display_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    long_description = models.TextField(blank=True, help_text='markdown — shown on the course detail page')
    thumbnail_url = models.URLField(blank=True)
    price_inr = models.PositiveIntegerField(default=50_000, help_text='Price in INR')
    is_active = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.display_name

    @property
    def price_display(self):
        return f'₹{self.price_inr:,}'


class CryptoVideoTopic(models.Model):
    course = models.ForeignKey(CryptoCourse, on_delete=models.CASCADE, related_name='video_topics')
    name = models.CharField(max_length=160)
    slug = models.SlugField()
    order = models.PositiveSmallIntegerField(default=0)
    is_free_preview = models.BooleanField(
        default=False,
        help_text='If true, accessible without purchase (trailer/intro content).',
    )

    class Meta:
        ordering = ['order']
        unique_together = ['course', 'slug']

    def __str__(self):
        return f'{self.course.name} · {self.name}'


class CryptoVideo(models.Model):
    topic = models.ForeignKey(CryptoVideoTopic, on_delete=models.CASCADE, related_name='videos')
    title = models.CharField(max_length=200)
    slug = models.SlugField()
    description = models.TextField(blank=True, help_text='markdown')
    video_url = models.URLField(help_text='youtube, vimeo, google drive, or direct .mp4')
    thumbnail_url = models.URLField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']
        unique_together = ['topic', 'slug']

    def __str__(self):
        return self.title

    @property
    def embed_url(self):
        url = (self.video_url or '').strip()
        yt = re.search(r'(?:youtube\.com/(?:watch\?v=|embed/|shorts/|live/|v/)|youtu\.be/)([\w-]{11})', url)
        if yt:
            return f'https://www.youtube.com/embed/{yt.group(1)}'
        vm = re.search(r'vimeo\.com/(?:video/)?(\d+)', url)
        if vm:
            return f'https://player.vimeo.com/video/{vm.group(1)}'
        gd = re.search(r'/file/d/([^/]+)', url) or re.search(r'[?&]id=([^&]+)', url)
        if gd:
            return f'https://drive.google.com/file/d/{gd.group(1)}/preview'
        return url

    @property
    def is_direct_file(self):
        return bool(re.search(r'\.(mp4|webm|ogg)(\?|$)', (self.video_url or ''), re.I))


class CryptoVideoChapter(models.Model):
    video = models.ForeignKey(CryptoVideo, on_delete=models.CASCADE, related_name='chapters')
    timestamp_seconds = models.PositiveIntegerField(help_text='start time in seconds')
    title = models.CharField(max_length=200)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['timestamp_seconds', 'order']

    def __str__(self):
        return f'{self.video.slug} · {self.timestamp_seconds}s · {self.title}'


class CryptoVideoProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='crypto_video_progress',
    )
    video = models.ForeignKey(CryptoVideo, on_delete=models.CASCADE, related_name='progress')
    position_seconds = models.FloatField(default=0)
    duration_seconds = models.FloatField(default=0)
    completed = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'video']

    def __str__(self):
        state = 'done' if self.completed else int(self.position_seconds)
        return f'{self.user.username} · {self.video.slug} · {state}'


class CryptoVideoNote(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='crypto_video_notes',
    )
    video = models.ForeignKey(CryptoVideo, on_delete=models.CASCADE, related_name='notes')
    timestamp_seconds = models.PositiveIntegerField(default=0)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp_seconds']

    def __str__(self):
        return f'{self.user.username} · {self.video.slug} @ {self.timestamp_seconds}s'
