# Django Video Collector

A Django web application to collect and organize your favorite YouTube videos.

## Features

### Part 1 - Basic Video Collection ✅
- Add YouTube videos by URL
- Store video name, URL, and optional notes
- Display list of all videos with embedded players
- Search videos by name
- Django messages for user feedback
- Form validation for YouTube URLs
- Prevents duplicate videos

### Part 2 - Video Detail Page ✅
- Click video name to see detail page
- Shows all video information:
  - Video name
  - Video ID
  - Full URL
  - Notes (if provided)
  - Embedded YouTube player
- Uses `get_object_or_404()` for proper 404 handling
- Delete button with JavaScript confirmation (optional challenge)

### Part 3 - Tests ✅
- **test_video_detail_shows_all_info**: Verifies detail page shows all video data
- **test_video_detail_nonexistent_returns_404**: Verifies 404 for non-existent videos
- Plus 12 additional tests for complete coverage

## Installation

1. Clone this repository

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
cd video_collection
python manage.py migrate
```

5. Run the development server:
```bash
python manage.py runserver
```

6. Visit http://127.0.0.1:8000

## Running Tests

```bash
cd video_collection
python manage.py test
```

All 14 tests should pass! ✅

## Project Structure

```
video_collector/
├── video_collection/           # Django project
│   ├── manage.py
│   ├── video_collection/       # Project settings
│   │   ├── settings.py
│   │   └── urls.py
│   └── video_collection_app/   # Main app
│       ├── models.py           # Video model
│       ├── views.py            # Views (video_list, video_detail, delete_video)
│       ├── forms.py            # VideoForm and SearchForm
│       ├── urls.py             # URL patterns
│       ├── tests.py            # 14 comprehensive tests
│       ├── admin.py            # Admin registration
│       └── templates/
│           └── video_collection_app/
│               ├── base.html
│               ├── video_list.html
│               └── video_detail.html
├── .gitignore
├── requirements.txt
└── README.md
```

## Code Comments

All code is thoroughly commented explaining:
- What each function does
- What each model field represents
- How validation works
- What each test verifies

## Models

### Video Model
```python
class Video(models.Model):
    name = models.CharField(max_length=200)          # Video title
    url = models.CharField(max_length=400)           # Full YouTube URL
    notes = models.TextField(blank=True, null=True)  # Optional notes
    video_id = models.CharField(max_length=40, unique=True)  # YouTube video ID
```

**Features:**
- Automatically extracts video_id from YouTube URL
- Validates URL is from YouTube
- Prevents duplicate videos (unique video_id)

## Views

### video_list
- Displays all videos
- Handles adding new videos (POST)
- Handles searching videos (GET with search_term)
- Shows Django messages for feedback

### video_detail
- Shows all information about one video
- Uses `get_object_or_404()` for 404 handling
- Displays embedded YouTube player

### delete_video
- Deletes a video (POST only)
- Shows confirmation message
- Redirects to video list

## URLs

- `/` - Video list (home page)
- `/video/<id>` - Video detail page
- `/video/<id>/delete` - Delete video

## Forms

### VideoForm
- Fields: name, url, notes
- video_id is auto-generated from URL

### SearchForm
- Single field: search_term
- Used to filter videos by name

## Tests (14 total)

### Model Tests (4)
- test_create_video
- test_create_video_no_notes
- test_invalid_url_raises_validation_error
- test_duplicate_video_raises_integrity_error

### Video List Tests (4)
- test_video_list_shows_all_videos
- test_video_list_empty_message
- test_add_video
- test_add_invalid_url

### Video Detail Tests (3) - **Part 3 Requirement**
- test_video_detail_shows_all_info ✅
- test_video_detail_nonexistent_returns_404 ✅
- test_video_detail_without_notes

### Delete Tests (2) - **Optional Challenge**
- test_delete_video
- test_delete_nonexistent_video_returns_404

### Search Tests (1)
- test_search_videos

## Optional Challenge - Additional Invalid URLs

Current validation checks:
- URL must start with `https://www.youtube.com/watch`
- Must have `v=` parameter

**Suggested additional URL validation checks:**

1. **Invalid domains:**
   ```python
   'https://www.youtu.be/abc'  # Short URL format
   'https://youtube.com/watch?v=abc'  # Missing www
   'http://www.youtube.com/watch?v=abc'  # HTTP instead of HTTPS
   ```

2. **Missing or malformed video ID:**
   ```python
   'https://www.youtube.com/watch'  # No video ID
   'https://www.youtube.com/watch?v='  # Empty video ID
   'https://www.youtube.com/watch?time=123'  # No v parameter
   ```

3. **Non-YouTube URLs:**
   ```python
   'https://www.vimeo.com/123456'
   'https://www.dailymotion.com/video/abc'
   ```

To implement these checks, update the `save()` method in models.py with additional validation.

## Technologies

- Python 3
- Django 5.2.8
- SQLite database
- HTML/CSS
- Sakura CSS framework
- JavaScript (for delete confirmation)

## Features Implemented

✅ Part 1: Video collection with messages and forms
✅ Part 2: Video detail page with get_object_or_404
✅ Part 2: Links from video list to detail pages
✅ Part 2: Delete button (optional challenge)
✅ Part 3: Tests for video detail page
✅ All code thoroughly commented

## Usage

### Add a Video
1. Enter video name
2. Paste full YouTube URL (e.g., https://www.youtube.com/watch?v=dQw4w9WgXcQ)
3. Add optional notes
4. Click "Add Video"

### View Video Details
- Click on any video name to see full details

### Search Videos
- Enter search term in search box
- Click "Search"
- Click "Clear" to show all videos

### Delete a Video
1. Go to video detail page
2. Click "Delete Video" button
3. Confirm deletion in popup

## Django Messages

The app uses Django's messages framework to provide user feedback:
- ✅ "Video added successfully!" - When video is added
- ⚠️ "Invalid YouTube URL" - When URL is not valid YouTube URL
- ⚠️ "You already added that video" - When trying to add duplicate
- ⚠️ "Please check the data entered" - When form has errors
- ℹ️ "Video deleted" - When video is deleted

## Author
Raquel Velis 

## Citations
https://claude.ai/new
https://gemini.google.com/