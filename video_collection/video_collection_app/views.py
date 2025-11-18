from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.db.models.functions import Lower
from .models import Video
from .forms import VideoForm, SearchForm

# View to display list of videos and handle adding new videos
def video_list(request):
    # Handle search if search form submitted
    search_form = SearchForm(request.GET)
    if search_form.is_valid():
        search_term = search_form.cleaned_data['search_term']
        # Filter videos by name if search term provided
        videos = Video.objects.filter(name__icontains=search_term).order_by(Lower('name'))
    else:
        # Show all videos sorted by name
        videos = Video.objects.order_by(Lower('name'))
    
    # Handle adding new video if form submitted
    if request.method == 'POST':
        new_video_form = VideoForm(request.POST)
        if new_video_form.is_valid():
            try:
                # Try to save the new video
                new_video_form.save()
                # Show success message
                messages.info(request, 'Video added successfully!')
                # Redirect to refresh page and show new video
                return redirect('video_list')
            except ValidationError:
                # YouTube URL was invalid
                messages.warning(request, 'Invalid YouTube URL')
            except IntegrityError:
                # Video with this ID already exists
                messages.warning(request, 'You already added that video')
        else:
            # Form data was invalid
            messages.warning(request, 'Please check the data entered')
    
    # Create empty form for adding videos
    new_video_form = VideoForm()
    
    # Render template with videos, forms, and search term
    return render(request, 'video_collection_app/video_list.html', {
        'videos': videos,
        'new_video_form': new_video_form,
        'search_form': search_form
    })


# View to display details about one specific video
def video_detail(request, video_pk):
    # Get video by primary key, or show 404 if not found
    video = get_object_or_404(Video, pk=video_pk)
    
    # Render detail template with video data
    return render(request, 'video_collection_app/video_detail.html', {
        'video': video
    })


# View to delete a video
def delete_video(request, video_pk):
    # Get video by primary key, or show 404 if not found
    video = get_object_or_404(Video, pk=video_pk)
    
    # Only delete if POST request (prevents accidental deletion from GET)
    if request.method == 'POST':
        video.delete()
        # Show success message
        messages.info(request, f'Video "{video.name}" deleted')
        # Redirect to video list
        return redirect('video_list')
    
    # If not POST, just redirect to video list
    return redirect('video_list')

