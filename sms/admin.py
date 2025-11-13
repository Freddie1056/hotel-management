from django.contrib import admin
from .models import SmsLog

@admin.register(SmsLog)
class SmsLogAdmin(admin.ModelAdmin):
    list_display = ('guest', 'type', 'sent_at', 'status')
    list_filter = ('type', 'status')
    search_fields = ('guest__first_name', 'guest__last_name', 'message')
