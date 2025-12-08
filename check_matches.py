#!/usr/bin/env python
import os
import sys
import django

# Setup Django
sys.path.insert(0, '/home/acer/new folder/football_app')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.matches.models import Match, MatchPlayer
from apps.authentication.models import User

print("=== DATABASE STATUS ===")
print(f"Total Users: {User.objects.count()}")
print(f"Total Matches: {Match.objects.count()}")
print(f"Total MatchPlayers: {MatchPlayer.objects.count()}")

print("\n=== ALL USERS ===")
for u in User.objects.all():
    print(f"  ID: {u.id}, Email: {u.email}, Username: {u.username}")

print("\n=== ALL MATCHES ===")
for m in Match.objects.all():
    print(f"  ID: {m.id}, Type: {m.match_type}, Host: {m.host.email}, Players: {m.current_players}")

print("\n=== ALL MATCH PLAYERS ===")
for mp in MatchPlayer.objects.all().select_related('player', 'match'):
    print(f"  Player ID: {mp.player.id} ({mp.player.email}), Match ID: {mp.match.id}, Match Type: {mp.match.match_type}")

# Check specific user
print("\n=== CHECKING SPECIFIC USER ===")
try:
    # Try to find the user from the token in the screenshot
    test_user = User.objects.get(email="jafar356m@gmail.com")
    print(f"User: {test_user.email} (ID: {test_user.id})")
    
    # Check their match players
    user_match_players = MatchPlayer.objects.filter(player=test_user)
    print(f"MatchPlayer records for this user: {user_match_players.count()}")
    for mp in user_match_players:
        print(f"  - Match ID: {mp.match.id}, Type: {mp.match.match_type}")
    
    # Check matches where they're host
    hosted_matches = Match.objects.filter(host=test_user)
    print(f"Matches hosted by this user: {hosted_matches.count()}")
    for m in hosted_matches:
        print(f"  - Match ID: {m.id}, Type: {m.match_type}")
        
except User.DoesNotExist:
    print("User jafar356m@gmail.com not found")
