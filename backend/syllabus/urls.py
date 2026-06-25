from django.urls import path
from .views import SyllabusView

urlpatterns = [
    path('', SyllabusView.as_view(), name='syllabus'),
]
