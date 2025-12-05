"""
Views for turf and slot management.
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from datetime import datetime, date
from .models import Turf, TurfSlot
from .serializers import TurfSerializer, TurfDetailSerializer, TurfSlotSerializer


class TurfListView(generics.ListAPIView):
    """List all active turfs with optional filtering."""
    serializer_class = TurfSerializer
    permission_classes = (AllowAny,)
    
    def get_queryset(self):
        queryset = Turf.objects.filter(is_active=True)
        
        # Filter by city
        city = self.request.query_params.get('city', None)
        if city:
            queryset = queryset.filter(city__icontains=city)
        
        # Filter by size
        size = self.request.query_params.get('size', None)
        if size:
            queryset = queryset.filter(size__icontains=size)
        
        # Filter by price range
        min_price = self.request.query_params.get('min_price', None)
        max_price = self.request.query_params.get('max_price', None)
        if min_price:
            queryset = queryset.filter(price_per_hour__gte=min_price)
        if max_price:
            queryset = queryset.filter(price_per_hour__lte=max_price)
        
        return queryset


class TurfDetailView(generics.RetrieveAPIView):
    """Get detailed information about a specific turf."""
    queryset = Turf.objects.filter(is_active=True)
    serializer_class = TurfDetailSerializer
    permission_classes = (AllowAny,)


class TurfSlotAvailabilityView(generics.GenericAPIView):
    """Get available slots for a turf on a specific date."""
    permission_classes = (AllowAny,)
    
    def get(self, request, turf_id):
        try:
            turf = Turf.objects.get(id=turf_id, is_active=True)
        except Turf.DoesNotExist:
            return Response(
                {'error': 'Turf not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Get date from query params
        date_str = request.query_params.get('date', None)
        if not date_str:
            return Response(
                {'error': 'Date parameter is required (YYYY-MM-DD)'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            slot_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return Response(
                {'error': 'Invalid date format. Use YYYY-MM-DD'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get available slots
        slots = TurfSlot.objects.filter(
            turf=turf,
            date=slot_date,
            is_booked=False
        )
        
        serializer = TurfSlotSerializer(slots, many=True)
        return Response({
            'turf': TurfSerializer(turf).data,
            'date': date_str,
            'available_slots': serializer.data
        })
