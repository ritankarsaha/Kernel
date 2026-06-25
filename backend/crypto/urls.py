from django.urls import path
from . import views

urlpatterns = [
    path('', views.CryptoCourseListView.as_view(), name='crypto-course-list'),
    # fixed-prefix paths must come before the <slug:name> catch-all
    path('videos/<int:pk>/progress/', views.update_crypto_video_progress, name='crypto-video-progress'),
    path('videos/<int:pk>/notes/', views.crypto_video_notes, name='crypto-video-notes'),
    path('notes/<int:pk>/', views.delete_crypto_video_note, name='crypto-video-note-delete'),
    path('<slug:name>/', views.CryptoCourseDetailView.as_view(), name='crypto-course-detail'),
    path('<slug:course_name>/<slug:topic_slug>/<slug:video_slug>/', views.crypto_video_detail, name='crypto-video-detail'),
]
