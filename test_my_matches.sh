#!/bin/bash

# Quick API Test Script for My Matches
# This script will help you test the my-matches endpoint

echo "========================================="
echo "Football App - My Matches API Test"
echo "========================================="
echo ""

# Prompt for credentials
read -p "Enter email (default: jafar356m@gmail.com): " EMAIL
EMAIL=${EMAIL:-jafar356m@gmail.com}

read -sp "Enter password: " PASSWORD
echo ""
echo ""

BASE_URL="http://localhost:8000/api"

# Step 1: Login
echo "Step 1: Logging in as $EMAIL..."
LOGIN_RESPONSE=$(curl -s -X POST "$BASE_URL/auth/login/" \
  -H "Content-Type: application/json" \
  -d "{
    \"email\": \"$EMAIL\",
    \"password\": \"$PASSWORD\"
  }")

echo "$LOGIN_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$LOGIN_RESPONSE"
echo ""

# Extract access token
ACCESS_TOKEN=$(echo "$LOGIN_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin).get('access', ''))" 2>/dev/null)

if [ -z "$ACCESS_TOKEN" ]; then
    echo "❌ Login failed! Please check your credentials."
    exit 1
fi

echo "✅ Login successful!"
echo "Access Token: ${ACCESS_TOKEN:0:50}..."
echo ""

# Step 2: Get Profile
echo "========================================="
echo "Step 2: Getting your profile..."
echo "========================================="
PROFILE_RESPONSE=$(curl -s -X GET "$BASE_URL/auth/profile/" \
  -H "Authorization: Bearer $ACCESS_TOKEN")

echo "$PROFILE_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$PROFILE_RESPONSE"
echo ""

# Step 3: Get My Matches
echo "========================================="
echo "Step 3: Getting your matches..."
echo "========================================="
MY_MATCHES_RESPONSE=$(curl -s -X GET "$BASE_URL/matches/my-matches/" \
  -H "Authorization: Bearer $ACCESS_TOKEN")

echo "$MY_MATCHES_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$MY_MATCHES_RESPONSE"
echo ""

# Count matches
MATCH_COUNT=$(echo "$MY_MATCHES_RESPONSE" | python3 -c "import sys, json; data=json.load(sys.stdin); print(data.get('count', 0) if isinstance(data, dict) else 0)" 2>/dev/null)

echo "========================================="
echo "✅ Test Complete!"
echo "========================================="
echo "You have $MATCH_COUNT match(es)"
echo ""
echo "Your access token (save this for Postman):"
echo "$ACCESS_TOKEN"
echo ""
echo "To use in Postman:"
echo "1. Go to Authorization tab"
echo "2. Select 'Bearer Token'"
echo "3. Paste the token above"
