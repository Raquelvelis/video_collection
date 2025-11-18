from django.db import models
from django.core.exceptions import ValidationError

# Model to store video information
class Video(models.Model):
    # Name/title of the video
    name = models.CharField(max_length=200)
    
    # Full YouTube URL for the video
    url = models.CharField(max_length=400)
    
    # Optional notes about the video
    notes = models.TextField(blank=True, null=True)
    
    # Unique video ID extracted from YouTube URL
    video_id = models.CharField(max_length=40, unique=True)
    
    def save(self, *args, **kwargs):
        """Override save to extract video_id from URL and validate"""
        # Check if this is a valid YouTube URL
        if not self.url.startswith('https://www.youtube.com/watch'):
            raise ValidationError(f'Invalid YouTube URL {self.url}')
        
        # Extract video ID from URL (part after v=)
        # URL format: https://www.youtube.com/watch?v=VIDEO_ID
        url_id = self.url.split('v=')
        if len(url_id) < 2:
            raise ValidationError(f'Invalid YouTube URL format {self.url}')
        
        # Get the video ID (remove any extra parameters after &)
        self.video_id = url_id[1].split('&')[0]
        
        # Save the video
        super().save(*args, **kwargs)
    
    def __str__(self):
        """String representation shows video name and ID"""
        return f'ID: {self.pk}, Name: {self.name}, URL: {self.url}'

