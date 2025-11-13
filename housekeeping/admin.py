from django.contrib import admin
from .models import Housekeeping

@admin.register(Housekeeping)
class HousekeepingAdmin(admin.ModelAdmin):
    list_display = ('id', 'room', 'staff', 'task_date', 'status', 'created_at')
    list_filter = ('status', 'task_date')
    search_fields = ('room__room_number', 'staff__name')
