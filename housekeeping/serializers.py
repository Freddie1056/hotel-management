from rest_framework import serializers
from .models import Housekeeping
from rooms.serializers import RoomSerializer
from staff.serializers import StaffSerializer  # To be created

class HousekeepingSerializer(serializers.ModelSerializer):
    room = RoomSerializer(read_only=True)
    staff = StaffSerializer(read_only=True)

    class Meta:
        model = Housekeeping
        fields = '__all__'
