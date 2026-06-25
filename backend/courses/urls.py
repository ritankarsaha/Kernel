from django.urls import path
from .views import MyEnrollmentsView

urlpatterns = [
    path('my-enrollments/', MyEnrollmentsView.as_view(), name='my-enrollments'),
]
