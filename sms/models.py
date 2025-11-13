from django.db import models
from guests.models import Guest

class SmsLog(models.Model):
    MESSAGE_TYPE_CHOICES = (
        ('birthday', 'Birthday'),
        ('thank_you', 'Thank You'),
        ('checkin', 'Check-In Reminder'),
        ('promo', 'Promotion'),
    )

    guest = models.ForeignKey(Guest, on_delete=models.CASCADE, related_name='sms_logs')
    message = models.TextField()
    type = models.CharField(max_length=20, choices=MESSAGE_TYPE_CHOICES)
    sent_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=(('sent', 'Sent'), ('failed', 'Failed')), default='sent')

    def __str__(self):
        return f"{self.type} to {self.guest} at {self.sent_at}"
