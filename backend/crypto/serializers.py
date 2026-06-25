from rest_framework import serializers
from .models import (
    CryptoCourse, CryptoVideoTopic, CryptoVideo,
    CryptoVideoChapter, CryptoVideoProgress, CryptoVideoNote,
)


def _completed_video_ids(context):
    request = context.get('request')
    if not request or not request.user.is_authenticated:
        return set()
    cache = context.setdefault('_crypto_completed_ids', None)
    if cache is None:
        cache = set(
            CryptoVideoProgress.objects.filter(
                user=request.user, completed=True,
            ).values_list('video_id', flat=True)
        )
        context['_crypto_completed_ids'] = cache
    return cache


class CryptoCourseListSerializer(serializers.ModelSerializer):
    price_display = serializers.CharField(read_only=True)
    has_access = serializers.SerializerMethodField()

    class Meta:
        model = CryptoCourse
        fields = [
            'id', 'name', 'display_name', 'description', 'thumbnail_url',
            'price_inr', 'price_display', 'is_active', 'order', 'has_access',
        ]

    def get_has_access(self, obj):
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            return False
        from payments.models import CourseAccess
        return CourseAccess.objects.filter(
            user=request.user, course_type='crypto_course', course_id=obj.pk,
        ).exists()


class CryptoVideoChapterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CryptoVideoChapter
        fields = ['id', 'timestamp_seconds', 'title']


class CryptoVideoNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = CryptoVideoNote
        fields = ['id', 'timestamp_seconds', 'body', 'created_at']
        read_only_fields = ['id', 'created_at']


class CryptoVideoListItemSerializer(serializers.ModelSerializer):
    completed = serializers.SerializerMethodField()

    class Meta:
        model = CryptoVideo
        fields = ['id', 'title', 'slug', 'thumbnail_url', 'order', 'completed']

    def get_completed(self, obj):
        return obj.id in _completed_video_ids(self.context)


class CryptoVideoDetailSerializer(serializers.ModelSerializer):
    embed_url = serializers.CharField(read_only=True)
    is_direct_file = serializers.BooleanField(read_only=True)
    topic_name = serializers.CharField(source='topic.name', read_only=True)
    topic_slug = serializers.CharField(source='topic.slug', read_only=True)
    chapters = CryptoVideoChapterSerializer(many=True, read_only=True)

    class Meta:
        model = CryptoVideo
        fields = [
            'id', 'title', 'slug', 'description', 'video_url', 'embed_url',
            'is_direct_file', 'thumbnail_url', 'topic_name', 'topic_slug', 'chapters',
        ]


class CryptoVideoTopicSerializer(serializers.ModelSerializer):
    videos = CryptoVideoListItemSerializer(many=True, read_only=True)

    class Meta:
        model = CryptoVideoTopic
        fields = ['id', 'name', 'slug', 'is_free_preview', 'videos']


class CryptoCourseDetailSerializer(serializers.ModelSerializer):
    price_display = serializers.CharField(read_only=True)
    has_access = serializers.SerializerMethodField()
    video_topics = serializers.SerializerMethodField()

    class Meta:
        model = CryptoCourse
        fields = [
            'id', 'name', 'display_name', 'description', 'long_description',
            'thumbnail_url', 'price_inr', 'price_display', 'has_access', 'video_topics',
        ]

    def _has_access(self, obj):
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            return False
        cache_key = f'_crypto_access_{obj.pk}'
        if cache_key not in self.context:
            from payments.models import CourseAccess
            self.context[cache_key] = CourseAccess.objects.filter(
                user=request.user, course_type='crypto_course', course_id=obj.pk,
            ).exists()
        return self.context[cache_key]

    def get_has_access(self, obj):
        return self._has_access(obj)

    def get_video_topics(self, obj):
        has_access = self._has_access(obj)
        qs = obj.video_topics.prefetch_related('videos').all()
        if not has_access:
            qs = qs.filter(is_free_preview=True)
        return CryptoVideoTopicSerializer(qs, many=True, context=self.context).data
