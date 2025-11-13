from rest_framework import serializers
from .models import Reservation
from guests.serializers import GuestSerializer
from rooms.serializers import RoomSerializer

class ReservationSerializer(serializers.ModelSerializer):
    guest = GuestSerializer(read_only=True)
    room = RoomSerializer(read_only=True)

    class Meta:
        model = Reservation
        fields = '__all__'
