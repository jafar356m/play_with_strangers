"""
Serializers for match management and player availability.
"""
from rest_framework import serializers
from .models import Match, MatchPlayer, PlayerAvailability
from apps.authentication.serializers import UserSerializer
from apps.turfs.serializers import TurfSerializer, TurfSlotSerializer
from apps.turfs.models import TurfSlot


class MatchPlayerSerializer(serializers.ModelSerializer):
    """Serializer for match players."""
    player = UserSerializer(read_only=True)
    
    class Meta:
        model = MatchPlayer
        fields = ['id', 'player', 'joined_at', 'payment_status']


class MatchSerializer(serializers.ModelSerializer):
    """Basic serializer for match listing."""
    host = UserSerializer(read_only=True)
    turf = TurfSerializer(read_only=True)
    players_list = MatchPlayerSerializer(source='players', many=True, read_only=True)
    slots_remaining = serializers.SerializerMethodField()
    
    class Meta:
        model = Match
        fields = [
            'id', 'host', 'turf', 'slot', 'match_type', 'max_players',
            'current_players', 'status', 'cost_per_player', 'description',
            'is_auto_created', 'created_at', 'players_list', 'slots_remaining'
        ]
    
    def get_slots_remaining(self, obj):
        return obj.max_players - obj.current_players


class MatchDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for match with all information."""
    host = UserSerializer(read_only=True)
    turf = TurfSerializer(read_only=True)
    slot = TurfSlotSerializer(read_only=True)
    players_list = MatchPlayerSerializer(source='players', many=True, read_only=True)
    slots_remaining = serializers.SerializerMethodField()
    
    class Meta:
        model = Match
        fields = [
            'id', 'host', 'turf', 'slot', 'match_type', 'max_players',
            'current_players', 'status', 'cost_per_player', 'description',
            'is_auto_created', 'created_at', 'updated_at', 'players_list',
            'slots_remaining'
        ]
    
    def get_slots_remaining(self, obj):
        return obj.max_players - obj.current_players


class CreateMatchSerializer(serializers.ModelSerializer):
    """Serializer for creating a new match."""
    date = serializers.DateField(write_only=True)
    start_time = serializers.TimeField(write_only=True)
    end_time = serializers.TimeField(write_only=True)
    
    class Meta:
        model = Match
        fields = [
            'turf', 'slot', 'match_type', 'max_players',
            'cost_per_player', 'description',
            'date', 'start_time', 'end_time'
        ]
        read_only_fields = ['slot']
        extra_kwargs = {
            'cost_per_player': {'required': False, 'allow_null': True}
        }
    
    def create(self, validated_data):
        # Extract date/time fields
        date = validated_data.pop('date')
        start_time = validated_data.pop('start_time')
        end_time = validated_data.pop('end_time')
        turf = validated_data['turf']
        
        # Find or create slot
        slot, created = TurfSlot.objects.get_or_create(
            turf=turf,
            date=date,
            start_time=start_time,
            end_time=end_time,
            defaults={'is_booked': False}
        )
        
        if slot.is_booked:
            raise serializers.ValidationError("This time slot is already booked.")
            
        # Set host from request user
        validated_data['host'] = self.context['request'].user
        validated_data['current_players'] = 1  # Host is first player
        validated_data['slot'] = slot
        
        match = Match.objects.create(**validated_data)
        
        # Add host as first player
        MatchPlayer.objects.create(
            match=match,
            player=match.host,
            payment_status='paid'  # Host doesn't pay or pays upfront
        )
        
        # Mark slot as booked
        slot.is_booked = True
        slot.match = match
        slot.save()
        
        return match


class JoinMatchSerializer(serializers.Serializer):
    """Serializer for joining a match."""
    payment_id = serializers.CharField(required=False, allow_blank=True)


class PlayerAvailabilitySerializer(serializers.ModelSerializer):
    """Serializer for player availability."""
    player = UserSerializer(read_only=True)
    
    class Meta:
        model = PlayerAvailability
        fields = [
            'id', 'player', 'available_slots', 'match_type_preference',
            'is_active', 'created_at'
        ]
        read_only_fields = ['player', 'created_at']
    
    def validate_available_slots(self, value):
        """Validate the structure of available_slots JSON."""
        if not isinstance(value, list):
            raise serializers.ValidationError("available_slots must be a list")
        
        for slot in value:
            if not isinstance(slot, dict):
                raise serializers.ValidationError("Each slot must be a dictionary")
            
            required_fields = ['date', 'start_time', 'end_time']
            for field in required_fields:
                if field not in slot:
                    raise serializers.ValidationError(f"Each slot must have '{field}' field")
        
        return value
