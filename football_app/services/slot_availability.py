"""
Slot Availability Service for managing turf slot bookings.
"""

from datetime import datetime, timedelta, time
from typing import List, Dict
from django.db.models import Q
from apps.turfs.models import Turf, TurfSlot


class SlotAvailabilityService:
    """Service for managing turf slot availability."""
    
    @staticmethod
    def get_available_slots(turf_id: int, date_str: str) -> List[TurfSlot]:
        """
        Get all available (unbooked) slots for a turf on a specific date.
        
        Args:
            turf_id: ID of the turf
            date_str: Date string in format 'YYYY-MM-DD'
        
        Returns:
            List of available TurfSlot objects
        """
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        slots = TurfSlot.objects.filter(
            turf_id=turf_id,
            date=date_obj,
            is_booked=False
        ).order_by('start_time')
        
        return list(slots)
    
    @staticmethod
    def check_slot_conflict(turf_id: int, date_str: str, start_time_str: str, end_time_str: str) -> bool:
        """
        Check if a slot conflicts with existing bookings.
        
        Args:
            turf_id: ID of the turf
            date_str: Date string in format 'YYYY-MM-DD'
            start_time_str: Start time string in format 'HH:MM'
            end_time_str: End time string in format 'HH:MM'
        
        Returns:
            True if conflict exists, False otherwise
        """
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        start_time = datetime.strptime(start_time_str, '%H:%M').time()
        end_time = datetime.strptime(end_time_str, '%H:%M').time()
        
        # Check for overlapping booked slots
        conflicts = TurfSlot.objects.filter(
            turf_id=turf_id,
            date=date_obj,
            is_booked=True
        ).filter(
            Q(start_time__lt=end_time, end_time__gt=start_time)
        )
        
        return conflicts.exists()
    
    @staticmethod
    def reserve_slot(slot_id: int, match_id: int) -> bool:
        """
        Reserve a slot for a match.
        
        Args:
            slot_id: ID of the slot to reserve
            match_id: ID of the match
        
        Returns:
            True if successful, False if slot already booked
        """
        try:
            slot = TurfSlot.objects.get(id=slot_id, is_booked=False)
            slot.is_booked = True
            slot.match_id = match_id
            slot.save()
            return True
        except TurfSlot.DoesNotExist:
            return False
    
    @staticmethod
    def release_slot(slot_id: int) -> bool:
        """
        Release a reserved slot (e.g., when match is cancelled).
        
        Args:
            slot_id: ID of the slot to release
        
        Returns:
            True if successful
        """
        try:
            slot = TurfSlot.objects.get(id=slot_id)
            slot.is_booked = False
            slot.match = None
            slot.save()
            return True
        except TurfSlot.DoesNotExist:
            return False
    
    @staticmethod
    def generate_slots_for_turf(turf_id: int, start_date_str: str, end_date_str: str, 
                                slot_duration_minutes: int = 60) -> int:
        """
        Generate time slots for a turf for a date range.
        Useful for initial setup or bulk slot creation.
        
        Args:
            turf_id: ID of the turf
            start_date_str: Start date in format 'YYYY-MM-DD'
            end_date_str: End date in format 'YYYY-MM-DD'
            slot_duration_minutes: Duration of each slot in minutes
        
        Returns:
            Number of slots created
        """
        turf = Turf.objects.get(id=turf_id)
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
        
        # Define operating hours (can be made configurable)
        operating_start = time(6, 0)  # 6 AM
        operating_end = time(23, 0)   # 11 PM
        
        slots_created = 0
        current_date = start_date
        
        while current_date <= end_date:
            # Generate slots for this date
            current_time = datetime.combine(current_date, operating_start)
            end_time = datetime.combine(current_date, operating_end)
            
            while current_time < end_time:
                slot_start = current_time.time()
                current_time += timedelta(minutes=slot_duration_minutes)
                slot_end = current_time.time()
                
                # Create slot if it doesn't exist
                slot, created = TurfSlot.objects.get_or_create(
                    turf=turf,
                    date=current_date,
                    start_time=slot_start,
                    end_time=slot_end,
                    defaults={'is_booked': False}
                )
                
                if created:
                    slots_created += 1
            
            current_date += timedelta(days=1)
        
        return slots_created
