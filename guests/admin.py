from django.contrib import admin
from .models import Guest

@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'phone', 'email', 'birth_date', 'anniversary_date', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'phone')
