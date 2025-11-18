from django import forms
from .models import Video

# Form for adding a new video
class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        # Include name, url, and notes fields (video_id is auto-generated)
        fields = ['name', 'url', 'notes']


# Form for searching videos
class SearchForm(forms.Form):
    # Search term input field
    search_term = forms.CharField(required=False, label='Search')
