from django.urls import path
from . import views

# URL patterns for video collection app
urlpatterns = [
    # Home page - list all videos
    path('', views.video_list, name='video_list'),
    
    # Video detail page - shows one video
    path('video/<int:video_pk>', views.video_detail, name='video_detail'),
    
    # Delete video
    path('video/<int:video_pk>/delete', views.delete_video, name='delete_video'),
]
