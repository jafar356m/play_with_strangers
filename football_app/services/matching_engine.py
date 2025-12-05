"""
Smart Matching Engine for finding the best time slot for football matches.

This service implements an algorithm to:
1. Collect player availability time ranges
2. Normalize to fixed time blocks (30 or 60 minutes)
3. Count overlapping players for each block
4. Rank blocks by player count
5. Check turf availability
6. Select best block and create match
7. Notify available players
"""

from datetime import datetime, timedelta, time
from collections import defaultdict
from typing import List, Dict, Tuple
from django.db.models import Q
from apps.matches.models import PlayerAvailability, Match, MatchPlayer
from apps.turfs.models import Turf, TurfSlot
from apps.authentication.models import User


class MatchingEngine:
    """Engine for matching players based on availability."""
    
    def __init__(self, block_duration_minutes=60):
        """
        Initialize matching engine.
        
        Args:
            block_duration_minutes: Duration of each time block (30 or 60 minutes)
        """
        self.block_duration = block_duration_minutes
    
    def normalize_time_ranges(self, availabilities: List[Dict]) -> Dict[str, List[Tuple[time, time]]]:
        """
        Convert time ranges to fixed time blocks.
        
        Args:
            availabilities: List of availability dicts with date, start_time, end_time
        
        Returns:
            Dict mapping date to list of (start_time, end_time) tuples
        
        Example:
            Input: [{'date': '2025-12-04', 'start_time': '18:00', 'end_time': '20:30'}]
            Output: {'2025-12-04': [(18:00, 19:00), (19:00, 20:00), (20:00, 21:00)]}
        """
        blocks = defaultdict(list)
        
        for avail in availabilities:
            date_str = avail['date']
            start_str = avail['start_time']
            end_str = avail['end_time']
            
            # Parse times
            start_time = datetime.strptime(start_str, '%H:%M').time()
            end_time = datetime.strptime(end_str, '%H:%M').time()
            
            # Create datetime objects for calculation
            base_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            current = datetime.combine(base_date, start_time)
            end = datetime.combine(base_date, end_time)
            
            # Generate blocks
            while current < end:
                block_start = current.time()
                current += timedelta(minutes=self.block_duration)
                block_end = current.time()
                
                if current <= end:
                    blocks[date_str].append((block_start, block_end))
        
        return dict(blocks)
    
    def count_overlaps(self, player_availabilities: List[PlayerAvailability]) -> Dict[str, Dict]:
        """
        Count how many players are available for each time block.
        
        Args:
            player_availabilities: List of PlayerAvailability objects
        
        Returns:
            Dict with time blocks and player counts
            {
                '2025-12-04_18:00_19:00': {
                    'date': '2025-12-04',
                    'start_time': '18:00',
                    'end_time': '19:00',
                    'player_count': 8,
                    'player_ids': [1, 2, 3, ...]
                }
            }
        """
        block_counts = defaultdict(lambda: {'player_ids': [], 'player_count': 0})
        
        for player_avail in player_availabilities:
            player_id = player_avail.player.id
            slots = player_avail.available_slots
            
            # Normalize this player's availability
            normalized = self.normalize_time_ranges(slots)
            
            # Add player to each block
            for date_str, time_blocks in normalized.items():
                for start_time, end_time in time_blocks:
                    block_key = f"{date_str}_{start_time.strftime('%H:%M')}_{end_time.strftime('%H:%M')}"
                    
                    if player_id not in block_counts[block_key]['player_ids']:
                        block_counts[block_key]['player_ids'].append(player_id)
                        block_counts[block_key]['player_count'] += 1
                        block_counts[block_key]['date'] = date_str
                        block_counts[block_key]['start_time'] = start_time.strftime('%H:%M')
                        block_counts[block_key]['end_time'] = end_time.strftime('%H:%M')
        
        return dict(block_counts)
    
    def find_best_slot(self, match_type='5v5', city=None, min_players=4) -> Dict:
        """
        Find the best time slot with maximum player availability.
        
        Args:
            match_type: Type of match (5v5, 7v7, 11v11)
            city: Optional city filter for turf selection
            min_players: Minimum players required to create a match
        
        Returns:
            Dict with best slot information or None
        """
        # Get all active player availabilities for this match type
        player_availabilities = PlayerAvailability.objects.filter(
            is_active=True,
            match_type_preference=match_type
        ).select_related('player')
        
        if not player_availabilities.exists():
            return None
        
        # Count overlaps
        block_counts = self.count_overlaps(list(player_availabilities))
        
        if not block_counts:
            return None
        
        # Sort blocks by player count (descending)
        sorted_blocks = sorted(
            block_counts.items(),
            key=lambda x: x[1]['player_count'],
            reverse=True
        )
        
        # Try to find available turf for top blocks
        for block_key, block_data in sorted_blocks:
            if block_data['player_count'] < min_players:
                break  # No point checking further
            
            # Check turf availability
            turf_slot = self._find_available_turf(
                block_data['date'],
                block_data['start_time'],
                block_data['end_time'],
                match_type,
                city
            )
            
            if turf_slot:
                return {
                    'date': block_data['date'],
                    'start_time': block_data['start_time'],
                    'end_time': block_data['end_time'],
                    'available_players': block_data['player_count'],
                    'player_ids': block_data['player_ids'],
                    'turf_slot': turf_slot,
                    'turf_id': turf_slot.turf.id
                }
        
        return None
    
    def _find_available_turf(self, date_str, start_time_str, end_time_str, match_type, city=None):
        """Find an available turf slot for the given time."""
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        start_time = datetime.strptime(start_time_str, '%H:%M').time()
        end_time = datetime.strptime(end_time_str, '%H:%M').time()
        
        # Query for available slots
        query = Q(
            date=date_obj,
            start_time=start_time,
            end_time=end_time,
            is_booked=False
        )
        
        # Filter by turf size matching match type
        turf_query = Q(is_active=True, size__icontains=match_type)
        if city:
            turf_query &= Q(city__icontains=city)
        
        turfs = Turf.objects.filter(turf_query)
        
        # Find first available slot
        for turf in turfs:
            slot = TurfSlot.objects.filter(query, turf=turf).first()
            if slot:
                return slot
        
        return None
    
    def create_auto_match(self, best_slot: Dict) -> Match:
        """
        Create a match automatically from the best slot.
        
        Args:
            best_slot: Dict returned from find_best_slot()
        
        Returns:
            Created Match object
        """
        turf_slot = best_slot['turf_slot']
        player_ids = best_slot['player_ids']
        
        # Determine max players based on match type
        match_type = turf_slot.turf.size.split(',')[0].strip() if ',' in turf_slot.turf.size else turf_slot.turf.size
        max_players_map = {'5v5': 10, '7v7': 14, '11v11': 22}
        max_players = max_players_map.get(match_type, 10)
        
        # Calculate cost per player
        duration_hours = self.block_duration / 60
        total_cost = float(turf_slot.turf.price_per_hour) * duration_hours
        cost_per_player = total_cost / max_players
        
        # Select host (first player)
        host = User.objects.get(id=player_ids[0])
        
        # Create match
        match = Match.objects.create(
            host=host,
            turf=turf_slot.turf,
            slot=turf_slot,
            match_type=match_type,
            max_players=max_players,
            current_players=0,  # Will be updated when players join
            cost_per_player=cost_per_player,
            is_auto_created=True,
            description=f"Auto-matched game with {best_slot['available_players']} available players"
        )
        
        # Mark slot as booked
        turf_slot.is_booked = True
        turf_slot.match = match
        turf_slot.save()
        
        return match


# Example usage and testing
def example_usage():
    """
    Example of how to use the matching engine.
    """
    engine = MatchingEngine(block_duration_minutes=60)
    
    # Find best slot for 5v5 match
    best_slot = engine.find_best_slot(match_type='5v5', city='Mumbai', min_players=6)
    
    if best_slot:
        print(f"Best slot found:")
        print(f"  Date: {best_slot['date']}")
        print(f"  Time: {best_slot['start_time']} - {best_slot['end_time']}")
        print(f"  Available players: {best_slot['available_players']}")
        print(f"  Turf: {best_slot['turf_slot'].turf.name}")
        
        # Create match
        match = engine.create_auto_match(best_slot)
        print(f"  Created match ID: {match.id}")
    else:
        print("No suitable slot found")


# Example input/output documentation
"""
EXAMPLE INPUT:
--------------
Player availabilities in database:
- Player 1: [{'date': '2025-12-04', 'start_time': '18:00', 'end_time': '20:00'}]
- Player 2: [{'date': '2025-12-04', 'start_time': '17:00', 'end_time': '19:00'}]
- Player 3: [{'date': '2025-12-04', 'start_time': '18:30', 'end_time': '21:00'}]
- Player 4: [{'date': '2025-12-04', 'start_time': '18:00', 'end_time': '20:00'}]
- Player 5: [{'date': '2025-12-04', 'start_time': '19:00', 'end_time': '21:00'}]

EXAMPLE OUTPUT:
---------------
{
    'date': '2025-12-04',
    'start_time': '18:00',
    'end_time': '19:00',
    'available_players': 4,
    'player_ids': [1, 2, 3, 4],
    'turf_id': 3,
    'turf_slot': <TurfSlot object>
}

OPTIMIZATION SUGGESTIONS:
-------------------------
1. **Caching**: Cache normalized time blocks to avoid recalculation
2. **Database Indexing**: Add indexes on date, start_time, end_time in TurfSlot
3. **Async Processing**: Use Celery for background matching (run periodically)
4. **Scoring Algorithm**: Weight by:
   - Player skill level similarity
   - Geographic proximity
   - Historical match completion rate
5. **Machine Learning**: Predict player attendance based on historical data
6. **Real-time Updates**: Use WebSockets to notify players immediately
7. **Batch Processing**: Run matching engine every 15-30 minutes instead of on-demand
8. **Player Preferences**: Consider preferred positions for balanced teams
"""
