from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('accounts.urls')),
    path('api/v1/arena/', include('arena.urls')),
    path('api/v1/workshop/', include('workshop.urls')),
    path('api/v1/warroom/', include('warroom.urls')),
    path('api/v1/', include('activity.urls')),
    path('api/v1/courses/', include('courses.urls')),
    path('api/v1/crypto/', include('crypto.urls')),
    path('api/v1/payments/', include('payments.urls')),
    path('api/v1/syllabus/', include('syllabus.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
