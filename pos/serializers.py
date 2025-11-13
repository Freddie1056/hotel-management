from rest_framework import serializers
from .models import MenuItem, PosOrder, PosOrderItem
from reservations.serializers import ReservationSerializer

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = '__all__'

class PosOrderItemSerializer(serializers.ModelSerializer):
    menu_item = MenuItemSerializer(read_only=True)

    class Meta:
        model = PosOrderItem
        fields = '__all__'

class PosOrderSerializer(serializers.ModelSerializer):
    reservation = ReservationSerializer(read_only=True)
    items = PosOrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = PosOrder
        fields = '__all__'
