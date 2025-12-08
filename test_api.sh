#!/bin/bash

# Football App API Testing Script
# This script demonstrates how to test authenticated endpoints

BASE_URL="http://localhost:8000/api"

echo "========================================="
echo "Football App API Test"
echo "========================================="
echo ""

# Test 1: Register a new user (or use existing credentials)
echo "1. Testing Registration..."
REGISTER_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/register/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testplayer",
    "email": "testplayer@example.com",
    "password": "TestPass123!",
    "password2": "TestPass123!"
  }')

echo "$REGISTER_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$REGISTER_RESPONSE"
echo ""

# Extract access token from registration
ACCESS_TOKEN=$(echo "$REGISTER_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('access', ''))" 2>/dev/null)

# If registration failed (user exists), try login
if [ -z "$ACCESS_TOKEN" ]; then
    echo "Registration failed (user may exist). Trying login..."
    echo ""
    
    echo "2. Testing Login..."
    LOGIN_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/login/" \
      -H "Content-Type: application/json" \
      -d '{
        "email": "testplayer@example.com",
        "password": "TestPass123!"
      }')
    
    echo "$LOGIN_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$LOGIN_RESPONSE"
    echo ""
    
    ACCESS_TOKEN=$(echo "$LOGIN_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('access', ''))" 2>/dev/null)
fi

if [ -z "$ACCESS_TOKEN" ]; then
    echo "❌ Failed to get access token. Please check your credentials."
    exit 1
fi

echo "✅ Access Token obtained: ${ACCESS_TOKEN:0:50}..."
echo ""

# Test 2: Get My Matches (authenticated)
echo "========================================="
echo "3. Testing My Matches Endpoint..."
echo "========================================="
MY_MATCHES_RESPONSE=$(curl -s -X GET "$BASE_URL/matches/my-matches/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ACCESS_TOKEN")

echo "$MY_MATCHES_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$MY_MATCHES_RESPONSE"
echo ""

# Test 3: Get All Matches
echo "========================================="
echo "4. Testing All Matches Endpoint..."
echo "========================================="
ALL_MATCHES_RESPONSE=$(curl -s -X GET "$BASE_URL/matches/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ACCESS_TOKEN")

echo "$ALL_MATCHES_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$ALL_MATCHES_RESPONSE"
echo ""

# Test 4: Get User Profile
echo "========================================="
echo "5. Testing Profile Endpoint..."
echo "========================================="
PROFILE_RESPONSE=$(curl -s -X GET "$BASE_URL/auth/profile/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ACCESS_TOKEN")

echo "$PROFILE_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$PROFILE_RESPONSE"
echo ""

echo "========================================="
echo "✅ All tests completed!"
echo "========================================="
echo ""
echo "Your access token for manual testing:"
echo "$ACCESS_TOKEN"
echo ""
echo "Use it like this:"
echo "curl -H \"Authorization: Bearer $ACCESS_TOKEN\" $BASE_URL/matches/my-matches/"
