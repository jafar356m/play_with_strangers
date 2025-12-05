"""
Views for rating management.
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Rating
from .serializers import RatingSerializer, CreateRatingSerializer


class SubmitRatingView(generics.CreateAPIView):
    """Submit a rating for a player after a match."""
    serializer_class = CreateRatingSerializer
    permission_classes = (IsAuthenticated,)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Save with rater as current user
        rating = serializer.save(rater=request.user)
        
        return Response(
            RatingSerializer(rating).data,
            status=status.HTTP_201_CREATED
        )


class PlayerRatingsView(generics.ListAPIView):
    """Get all ratings for a specific player."""
    serializer_class = RatingSerializer
    permission_classes = (IsAuthenticated,)
    
    def get_queryset(self):
        player_id = self.kwargs.get('player_id')
        return Rating.objects.filter(rated_player_id=player_id)
