from django.db import models

class PageContent(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=200)
    body = models.TextField(help_text="HTML content")
    image_url = models.URLField(blank=True, null=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    CATEGORY_CHOICES = (
        ('rooms', 'Rooms'),
        ('restaurant', 'Restaurant'),
        ('spa', 'Spa'),
        ('events', 'Events'),
        ('other', 'Other'),
    )

    image_url = models.URLField()
    caption = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.caption or 'No Caption'}"
