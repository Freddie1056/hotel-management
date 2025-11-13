from django.contrib import admin
from .models import PageContent, GalleryImage

@admin.register(PageContent)
class PageContentAdmin(admin.ModelAdmin):
    list_display = ('slug', 'title', 'last_updated')
    search_fields = ('slug', 'title')

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('category', 'caption', 'uploaded_at')
    list_filter = ('category',)
    search_fields = ('caption',)
