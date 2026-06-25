from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import SyllabusPhase
from .serializers import SyllabusPhaseSerializer


class SyllabusView(generics.ListAPIView):
    serializer_class = SyllabusPhaseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SyllabusPhase.objects.prefetch_related('weeks__sessions').all()
