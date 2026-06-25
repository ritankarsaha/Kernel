from django.db.models import Prefetch
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404

from .models import CryptoCourse, CryptoVideoTopic, CryptoVideo, CryptoVideoProgress, CryptoVideoNote
from .serializers import (
    CryptoCourseListSerializer, CryptoCourseDetailSerializer,
    CryptoVideoDetailSerializer, CryptoVideoListItemSerializer,
    CryptoVideoNoteSerializer,
)

COMPLETE_RATIO = 0.9


def _check_access(user, course):
    """Return True if the user has paid access to this course."""
    if not user.is_authenticated:
        return False
    from payments.models import CourseAccess
    return CourseAccess.objects.filter(
        user=user, course_type='crypto_course', course_id=course.pk,
    ).exists()


class CryptoCourseListView(generics.ListAPIView):
    serializer_class = CryptoCourseListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return CryptoCourse.objects.filter(is_active=True)

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx['request'] = self.request
        return ctx


class CryptoCourseDetailView(generics.RetrieveAPIView):
    serializer_class = CryptoCourseDetailSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'name'

    def get_queryset(self):
        return CryptoCourse.objects.filter(is_active=True).prefetch_related(
            Prefetch('video_topics', queryset=CryptoVideoTopic.objects.prefetch_related('videos')),
        )

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx['request'] = self.request
        return ctx


@api_view(['GET'])
def crypto_video_detail(request, course_name, topic_slug, video_slug):
    """Single video page with embed url, chapters, prev/next, progress and notes."""
    video = get_object_or_404(
        CryptoVideo.objects.select_related('topic', 'topic__course').prefetch_related('chapters'),
        slug=video_slug,
        topic__slug=topic_slug,
        topic__course__name=course_name,
        topic__course__is_active=True,
    )

    course = video.topic.course
    if not video.topic.is_free_preview:
        if not request.user.is_authenticated:
            return Response({'detail': 'Authentication required.'}, status=status.HTTP_401_UNAUTHORIZED)
        if not _check_access(request.user, course):
            return Response(
                {'detail': 'Purchase this course to access this content.'},
                status=status.HTTP_403_FORBIDDEN,
            )

    siblings = list(video.topic.videos.all())
    idx = next((i for i, v in enumerate(siblings) if v.id == video.id), 0)
    prev_v = siblings[idx - 1] if idx > 0 else None
    next_v = siblings[idx + 1] if idx < len(siblings) - 1 else None
    related = [v for v in siblings if v.id != video.id][:6]
    ctx = {'request': request}

    progress = None
    notes = []
    if request.user.is_authenticated:
        p = CryptoVideoProgress.objects.filter(user=request.user, video=video).first()
        if p:
            progress = {'position_seconds': p.position_seconds, 'completed': p.completed}
        notes = CryptoVideoNoteSerializer(
            CryptoVideoNote.objects.filter(user=request.user, video=video), many=True,
        ).data

    return Response({
        'course': course_name,
        'video': CryptoVideoDetailSerializer(video).data,
        'progress': progress,
        'notes': notes,
        'prev': CryptoVideoListItemSerializer(prev_v, context=ctx).data if prev_v else None,
        'next': CryptoVideoListItemSerializer(next_v, context=ctx).data if next_v else None,
        'related': CryptoVideoListItemSerializer(related, many=True, context=ctx).data,
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_crypto_video_progress(request, pk):
    video = get_object_or_404(
        CryptoVideo.objects.select_related('topic', 'topic__course'), pk=pk,
    )
    if not video.topic.is_free_preview and not _check_access(request.user, video.topic.course):
        return Response({'detail': 'Access denied.'}, status=status.HTTP_403_FORBIDDEN)

    try:
        position = float(request.data.get('position', 0) or 0)
        duration = float(request.data.get('duration', 0) or 0)
    except (TypeError, ValueError):
        return Response({'error': 'invalid position/duration'}, status=status.HTTP_400_BAD_REQUEST)

    prog, _ = CryptoVideoProgress.objects.get_or_create(user=request.user, video=video)
    prog.position_seconds = max(position, 0)
    if duration > 0:
        prog.duration_seconds = duration
    newly_completed = False
    if not prog.completed and duration > 0 and position >= duration * COMPLETE_RATIO:
        prog.completed = True
        newly_completed = True
    prog.save()

    if newly_completed:
        from activity.utils import record_activity
        record_activity(
            user=request.user,
            activity_type='watched_video',
            title=f'watched · {video.topic.course.name} · {video.title}',
            metadata={'video_id': video.id, 'topic': video.topic.slug, 'module': 'crypto'},
        )

    return Response({'completed': prog.completed, 'position_seconds': prog.position_seconds})


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def crypto_video_notes(request, pk):
    video = get_object_or_404(CryptoVideo, pk=pk)
    if request.method == 'GET':
        qs = CryptoVideoNote.objects.filter(user=request.user, video=video)
        return Response(CryptoVideoNoteSerializer(qs, many=True).data)

    body = (request.data.get('body') or '').strip()
    if not body:
        return Response({'error': 'note body required'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        ts = int(float(request.data.get('timestamp_seconds', 0) or 0))
    except (TypeError, ValueError):
        ts = 0
    note = CryptoVideoNote.objects.create(
        user=request.user, video=video, timestamp_seconds=max(ts, 0), body=body,
    )
    return Response(CryptoVideoNoteSerializer(note).data, status=status.HTTP_201_CREATED)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_crypto_video_note(request, pk):
    note = get_object_or_404(CryptoVideoNote, pk=pk, user=request.user)
    note.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
