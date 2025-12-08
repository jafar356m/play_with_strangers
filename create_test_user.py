#!/usr/bin/env python
"""
Create a test user with a known password for frontend testing
"""
import os
import sys
import django

# Setup Django
sys.path.insert(0, '/home/acer/new folder/football_app')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.authentication.models import User
from apps.matches.models import Match, MatchPlayer

# Create or update test user
email = "test@football.com"
password = "test123"

try:
    user = User.objects.get(email=email)
    print(f"User {email} already exists")
except User.DoesNotExist:
    user = User.objects.create_user(
        username="testuser_frontend",
        email=email,
        password=password
    )
    print(f"✅ Created user: {email}")

# Set password (in case user existed)
user.set_password(password)
user.save()

print(f"\n=== TEST CREDENTIALS ===")
print(f"Email: {email}")
print(f"Password: {password}")
print(f"User ID: {user.id}")

# Check if user has any matches
match_count = MatchPlayer.objects.filter(player=user).count()
hosted_count = Match.objects.filter(host=user).count()

print(f"\n=== USER MATCHES ===")
print(f"Joined matches: {match_count}")
print(f"Hosted matches: {hosted_count}")

if match_count == 0 and hosted_count == 0:
    print("\n⚠️  This user has no matches yet.")
    print("You can:")
    print("1. Join existing matches via the frontend")
    print("2. Create a new match via the frontend")
    
    # Show available matches
    available_matches = Match.objects.filter(status='open')[:5]
    if available_matches:
        print(f"\n=== AVAILABLE MATCHES TO JOIN ===")
        for match in available_matches:
            print(f"  Match ID {match.id}: {match.match_type} at {match.turf.name} ({match.current_players}/{match.max_players} players)")

print("\n=== FRONTEND LOGIN ===")
print("1. Go to: http://localhost:5173/login")
print(f"2. Email: {email}")
print(f"3. Password: {password}")
print("4. Navigate to 'My Matches' to see your matches")
