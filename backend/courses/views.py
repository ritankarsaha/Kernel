from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Enrollment
from .serializers import EnrollmentSerializer


class MyEnrollmentsView(generics.ListAPIView):
    """Returns all active enrollments for the authenticated user."""
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Enrollment.objects
            .filter(
                user=self.request.user,
                is_active=True,
                batch__is_active=True,
                batch__cohort__is_active=True,
            )
            .select_related('batch', 'batch__cohort', 'batch__cohort__program')
            .order_by('-enrolled_at')
        )
