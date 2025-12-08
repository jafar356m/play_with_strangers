"""
Views for match management, joining, and availability matching.
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db import transaction
from .models import Match, MatchPlayer, PlayerAvailability
from .serializers import (
    MatchSerializer, MatchDetailSerializer, CreateMatchSerializer,
    JoinMatchSerializer, PlayerAvailabilitySerializer
)
from services.matching_engine import MatchingEngine
from services.payment_service import PaymentService


class MatchListView(generics.ListAPIView):
    """List all open matches with optional filtering."""
    serializer_class = MatchSerializer
    permission_classes = (AllowAny,)
    
    def get_queryset(self):
        queryset = Match.objects.filter(status__in=['open', 'full'])
        
        # Filter by match type
        match_type = self.request.query_params.get('match_type', None)
        if match_type:
            queryset = queryset.filter(match_type=match_type)
        
        # Filter by city
        city = self.request.query_params.get('city', None)
        if city:
            queryset = queryset.filter(turf__city__icontains=city)
        
        # Filter by status
        status_filter = self.request.query_params.get('status', None)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset.select_related('host', 'turf', 'slot').prefetch_related('players')


class MatchDetailView(generics.RetrieveAPIView):
    """Get detailed information about a specific match."""
    queryset = Match.objects.all()
    serializer_class = MatchDetailSerializer
    permission_classes = (AllowAny,)


class CreateMatchView(generics.CreateAPIView):
    """Create a new match."""
    serializer_class = CreateMatchSerializer
    permission_classes = (IsAuthenticated,)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        match = serializer.save()
        
        # Return detailed match info
        return Response(
            MatchDetailSerializer(match).data,
            status=status.HTTP_201_CREATED
        )


class JoinMatchView(APIView):
    """Join an existing match."""
    permission_classes = (IsAuthenticated,)
    
    @transaction.atomic
    def post(self, request, match_id):
        try:
            match = Match.objects.select_for_update().get(id=match_id)
        except Match.DoesNotExist:
            return Response(
                {'error': 'Match not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if match is open
        if match.status != 'open':
            return Response(
                {'error': 'Match is not open for joining'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if player already joined
        if MatchPlayer.objects.filter(match=match, player=request.user).exists():
            return Response(
                {'error': 'You have already joined this match'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if match is full
        if match.current_players >= match.max_players:
            return Response(
                {'error': 'Match is full'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Process payment (mock)
        serializer = JoinMatchSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        payment_service = PaymentService()
        payment = payment_service.create_payment_intent(
            amount=match.cost_per_player,
            metadata={
                'match_id': match.id,
                'player_id': request.user.id
            }
        )
        
        # Add player to match
        match_player = MatchPlayer.objects.create(
            match=match,
            player=request.user,
            payment_status='pending'  # Would be 'paid' after real payment
        )
        
        # Update match player count
        match.current_players += 1
        match.update_status()
        
        # Update player profile
        profile = request.user.profile
        profile.total_matches += 1
        profile.save()
        
        return Response({
            'message': 'Successfully joined match',
            'match': MatchDetailSerializer(match).data,
            'payment': payment
        })


class LeaveMatchView(APIView):
    """Leave a match."""
    permission_classes = (IsAuthenticated,)
    
    @transaction.atomic
    def post(self, request, match_id):
        try:
            match = Match.objects.select_for_update().get(id=match_id)
        except Match.DoesNotExist:
            return Response(
                {'error': 'Match not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if player is in match
        try:
            match_player = MatchPlayer.objects.get(match=match, player=request.user)
        except MatchPlayer.DoesNotExist:
            return Response(
                {'error': 'You are not in this match'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Cannot leave if you're the host
        if match.host == request.user:
            return Response(
                {'error': 'Host cannot leave the match. Cancel it instead.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Process refund if paid
        if match_player.payment_status == 'paid':
            payment_service = PaymentService()
            payment_service.refund_payment(
                payment_id=f"mock_payment_{match_player.id}",
                amount=match.cost_per_player
            )
        
        # Remove player
        match_player.delete()
        match.current_players -= 1
        match.update_status()
        
        return Response({'message': 'Successfully left match'})


class MyMatchesView(generics.ListAPIView):
    """Get matches for the current user."""
    serializer_class = MatchSerializer
    permission_classes = (IsAuthenticated,)
    
    def get_queryset(self):
        from django.db.models import Q
        user = self.request.user
        
        # Get matches where user is player (via MatchPlayer)
        match_ids = MatchPlayer.objects.filter(player=user).values_list('match_id', flat=True)
        
        # Get matches where user is host OR player
        queryset = Match.objects.filter(
            Q(id__in=match_ids) | Q(host=user)
        ).select_related(
            'host', 'turf', 'slot'
        ).prefetch_related('players').distinct()
        
        # Filter by status
        status_filter = self.request.query_params.get('status', None)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        return queryset


class SubmitAvailabilityView(generics.CreateAPIView):
    """Submit player availability for matching."""
    serializer_class = PlayerAvailabilitySerializer
    permission_classes = (IsAuthenticated,)
    
    def create(self, request, *args, **kwargs):
        # Deactivate previous availabilities
        PlayerAvailability.objects.filter(
            player=request.user,
            is_active=True
        ).update(is_active=False)
        
        # Create new availability
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(player=request.user)
        
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class FindBestSlotView(APIView):
    """Find the best time slot for a group of players."""
    permission_classes = (IsAuthenticated,)
    
    def post(self, request):
        match_type = request.data.get('match_type', '5v5')
        city = request.data.get('city', None)
        min_players = request.data.get('min_players', 4)
        
        # Initialize matching engine
        engine = MatchingEngine(block_duration_minutes=60)
        
        # Find best slot
        best_slot = engine.find_best_slot(
            match_type=match_type,
            city=city,
            min_players=min_players
        )
        
        if not best_slot:
            return Response(
                {'message': 'No suitable slot found with enough players'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Optionally auto-create match
        auto_create = request.data.get('auto_create', False)
        if auto_create:
            match = engine.create_auto_match(best_slot)
            return Response({
                'message': 'Match created successfully',
                'best_slot': best_slot,
                'match': MatchDetailSerializer(match).data
            })
        
        return Response({
            'message': 'Best slot found',
            'best_slot': {
                'date': best_slot['date'],
                'start_time': best_slot['start_time'],
                'end_time': best_slot['end_time'],
                'available_players': best_slot['available_players'],
                'turf_id': best_slot['turf_id']
            }
        })
