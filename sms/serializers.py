from rest_framework import serializers
from .models import SmsLog
from guests.serializers import GuestSerializer

class SmsLogSerializer(serializers.ModelSerializer):
    guest = GuestSerializer(read_only=True)

    class Meta:
        model = SmsLog
        fields = '__all__'
