"""
Serializers for turf and slot management.
"""
from rest_framework import serializers
from .models import Turf, TurfSlot


class TurfSlotSerializer(serializers.ModelSerializer):
    """Serializer for turf slots."""
    
    class Meta:
        model = TurfSlot
        fields = ['id', 'date', 'start_time', 'end_time', 'is_booked', 'match']
        read_only_fields = ['id', 'is_booked', 'match']


class TurfSerializer(serializers.ModelSerializer):
    """Basic serializer for turf listing."""
    
    class Meta:
        model = Turf
        fields = [
            'id', 'name', 'description', 'address', 'city', 'state',
            'pincode', 'latitude', 'longitude', 'price_per_hour',
            'amenities', 'turf_type', 'size', 'cover_image', 'images',
            'contact_name', 'contact_phone', 'is_active'
        ]


class TurfDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for turf with available slots."""
    available_slots = serializers.SerializerMethodField()
    
    class Meta:
        model = Turf
        fields = [
            'id', 'name', 'description', 'address', 'city', 'state',
            'pincode', 'latitude', 'longitude', 'price_per_hour',
            'amenities', 'turf_type', 'size', 'cover_image', 'images',
            'contact_name', 'contact_phone', 'contact_email',
            'is_active', 'available_slots', 'created_at'
        ]
    
    def get_available_slots(self, obj):
        """Get available slots for the next 7 days."""
        from datetime import date, timedelta
        today = date.today()
        end_date = today + timedelta(days=7)
        
        slots = TurfSlot.objects.filter(
            turf=obj,
            date__gte=today,
            date__lte=end_date,
            is_booked=False
        )
        return TurfSlotSerializer(slots, many=True).data
