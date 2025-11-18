from django.test import TestCase
from django.urls import reverse
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from .models import Video


# Tests for Video model
class TestVideoModel(TestCase):
    
    def test_create_video(self):
        """Test creating a valid video"""
        video = Video.objects.create(
            name='Django Tutorial',
            url='https://www.youtube.com/watch?v=abc123',
            notes='Great tutorial'
        )
        self.assertEqual(video.name, 'Django Tutorial')
        self.assertEqual(video.video_id, 'abc123')
        self.assertEqual(Video.objects.count(), 1)
    
    def test_create_video_no_notes(self):
        """Test creating video without notes"""
        video = Video.objects.create(
            name='Django Tutorial',
            url='https://www.youtube.com/watch?v=abc123'
        )
        self.assertIsNone(video.notes)
    
    def test_invalid_url_raises_validation_error(self):
        """Test that invalid URL raises ValidationError"""
        invalid_video = Video(
            name='Example',
            url='https://www.github.com/watch?v=abc123'
        )
        with self.assertRaises(ValidationError):
            invalid_video.save()
    
    def test_duplicate_video_raises_integrity_error(self):
        """Test that duplicate video_id raises IntegrityError"""
        Video.objects.create(
            name='Django Tutorial',
            url='https://www.youtube.com/watch?v=abc123'
        )
        # Try to create another video with same video_id
        with self.assertRaises(IntegrityError):
            Video.objects.create(
                name='Another Tutorial',
                url='https://www.youtube.com/watch?v=abc123'
            )


# Tests for video list view
class TestVideoList(TestCase):
    
    def test_video_list_shows_all_videos(self):
        """Test that all videos are displayed on list page"""
        # Create test videos
        video1 = Video.objects.create(name='Video 1', url='https://www.youtube.com/watch?v=abc')
        video2 = Video.objects.create(name='Video 2', url='https://www.youtube.com/watch?v=def')
        
        response = self.client.get(reverse('video_list'))
        
        # Check both videos are in response
        self.assertContains(response, 'Video 1')
        self.assertContains(response, 'Video 2')
        
        # Check video count in context
        self.assertEqual(len(response.context['videos']), 2)
    
    def test_video_list_empty_message(self):
        """Test message shown when no videos"""
        response = self.client.get(reverse('video_list'))
        self.assertContains(response, 'No videos')
    
    def test_add_video(self):
        """Test adding a video through POST"""
        video_data = {
            'name': 'Test Video',
            'url': 'https://www.youtube.com/watch?v=test123',
            'notes': 'Test notes'
        }
        response = self.client.post(reverse('video_list'), video_data, follow=True)
        
        # Check video was created
        self.assertEqual(Video.objects.count(), 1)
        
        # Check success message
        self.assertContains(response, 'Video added successfully')
        
        # Check video appears on page
        self.assertContains(response, 'Test Video')
    
    def test_add_invalid_url(self):
        """Test adding video with invalid URL shows error"""
        video_data = {
            'name': 'Bad Video',
            'url': 'https://www.invalid.com/watch?v=test',
            'notes': ''
        }
        response = self.client.post(reverse('video_list'), video_data, follow=True)
        
        # Check no video was created
        self.assertEqual(Video.objects.count(), 0)
        
        # Check error message
        self.assertContains(response, 'Invalid YouTube URL')


# Tests for video detail view (PART 3 REQUIREMENT)
class TestVideoDetail(TestCase):
    
    def test_video_detail_shows_all_info(self):
        """Test that video detail page shows all information about a video"""
        # Create a test video with all fields
        video = Video.objects.create(
            name='Test Video',
            url='https://www.youtube.com/watch?v=test123',
            notes='These are test notes'
        )
        
        # Get the detail page for this video
        response = self.client.get(reverse('video_detail', args=[video.pk]))
        
        # Check status is 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Check all video information is displayed
        self.assertContains(response, 'Test Video')  # Name
        self.assertContains(response, 'test123')  # Video ID
        self.assertContains(response, video.url)  # URL
        self.assertContains(response, 'These are test notes')  # Notes
        
        # Check embedded video iframe is present
        self.assertContains(response, 'youtube.com/embed/test123')
    
    def test_video_detail_nonexistent_returns_404(self):
        """Test that requesting a video that doesn't exist returns 404"""
        # Try to get a video with ID that doesn't exist
        response = self.client.get(reverse('video_detail', args=[99999]))
        
        # Check status is 404 Not Found
        self.assertEqual(response.status_code, 404)
    
    def test_video_detail_without_notes(self):
        """Test video detail page for video with no notes"""
        # Create video without notes
        video = Video.objects.create(
            name='No Notes Video',
            url='https://www.youtube.com/watch?v=nonotes'
        )
        
        response = self.client.get(reverse('video_detail', args=[video.pk]))
        
        # Check video is shown
        self.assertContains(response, 'No Notes Video')
        
        # Check "no notes" message is shown
        self.assertContains(response, 'No notes')


# Tests for delete functionality (OPTIONAL CHALLENGE)
class TestDeleteVideo(TestCase):
    
    def test_delete_video(self):
        """Test deleting a video"""
        # Create a video
        video = Video.objects.create(
            name='To Delete',
            url='https://www.youtube.com/watch?v=delete123'
        )
        
        # Verify it exists
        self.assertEqual(Video.objects.count(), 1)
        
        # Delete it via POST
        response = self.client.post(reverse('delete_video', args=[video.pk]), follow=True)
        
        # Verify it was deleted
        self.assertEqual(Video.objects.count(), 0)
        
        # Check success message
        self.assertContains(response, 'deleted')
    
    def test_delete_nonexistent_video_returns_404(self):
        """Test deleting video that doesn't exist returns 404"""
        response = self.client.post(reverse('delete_video', args=[99999]))
        
        # Should return 404
        self.assertEqual(response.status_code, 404)


# Tests for search functionality
class TestSearchVideos(TestCase):
    
    def test_search_videos(self):
        """Test searching for videos by name"""
        # Create test videos
        Video.objects.create(name='Django Tutorial', url='https://www.youtube.com/watch?v=abc')
        Video.objects.create(name='Python Basics', url='https://www.youtube.com/watch?v=def')
        Video.objects.create(name='Django Advanced', url='https://www.youtube.com/watch?v=ghi')
        
        # Search for "Django"
        response = self.client.get(reverse('video_list'), {'search_term': 'Django'})
        
        # Check only Django videos are shown
        self.assertContains(response, 'Django Tutorial')
        self.assertContains(response, 'Django Advanced')
        self.assertNotContains(response, 'Python Basics')
        
        # Check count
        self.assertEqual(len(response.context['videos']), 2)

