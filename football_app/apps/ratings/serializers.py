"""
Serializers for ratings.
"""
from rest_framework import serializers
from .models import Rating
from apps.authentication.serializers import UserSerializer


class RatingSerializer(serializers.ModelSerializer):
    """Serializer for ratings."""
    rater = UserSerializer(read_only=True)
    rated_player = UserSerializer(read_only=True)
    
    class Meta:
        model = Rating
        fields = ['id', 'match', 'rater', 'rated_player', 'score', 'comment', 'created_at']
        read_only_fields = ['id', 'rater', 'created_at']


class CreateRatingSerializer(serializers.ModelSerializer):
    """Serializer for creating a rating."""
    
    class Meta:
        model = Rating
        fields = ['match', 'rated_player', 'score', 'comment']
    
    def validate(self, attrs):
        match = attrs['match']
        rater = self.context['request'].user
        rated_player = attrs['rated_player']
        
        # Check if match is completed
        if match.status != 'completed':
            raise serializers.ValidationError("Can only rate players after match is completed")
        
        # Check if rater was in the match
        if not match.players.filter(player=rater).exists():
            raise serializers.ValidationError("You must have participated in the match to rate players")
        
        # Check if rated player was in the match
        if not match.players.filter(player=rated_player).exists():
            raise serializers.ValidationError("Rated player must have participated in the match")
        
        # Cannot rate yourself
        if rater == rated_player:
            raise serializers.ValidationError("You cannot rate yourself")
        
        return attrs
