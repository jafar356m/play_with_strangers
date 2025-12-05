# API Endpoints Reference

## Base URL
```
Development: http://localhost:8000/api
Production: https://api.yourdomain.com/api
```

## Authentication

All authenticated endpoints require JWT token in header:
```
Authorization: Bearer {access_token}
```

### POST /auth/register/
Register a new user with player profile.

**Request Body:**
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "password2": "string",
  "first_name": "string",
  "last_name": "string",
  "phone": "string",
  "profile": {
    "skill_level": "beginner|intermediate|advanced|pro",
    "preferred_position": "goalkeeper|defender|midfielder|forward|any"
  }
}
```

**Response:** `201 Created`
```json
{
  "user": {...},
  "access": "jwt_token",
  "refresh": "refresh_token"
}
```

### POST /auth/login/
Login with email and password.

### POST /auth/logout/
Logout and blacklist refresh token.

### GET /auth/profile/
Get current user profile. (Authenticated)

### PUT /auth/profile/
Update user profile. (Authenticated)

### POST /auth/token/refresh/
Refresh access token using refresh token.

## Turfs

### GET /turfs/
List all active turfs with optional filters.

**Query Parameters:**
- `city`: Filter by city name
- `size`: Filter by turf size (5v5, 7v7, 11v11)
- `min_price`: Minimum price per hour
- `max_price`: Maximum price per hour

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Green Field Arena",
    "city": "Mumbai",
    "price_per_hour": 2000.00,
    "size": "5v5, 7v7",
    "amenities": ["parking", "changing_room", "water"],
    ...
  }
]
```

### GET /turfs/{id}/
Get detailed information about a specific turf.

### GET /turfs/{id}/slots/?date=YYYY-MM-DD
Get available slots for a turf on a specific date.

## Matches

### GET /matches/
List all matches with optional filters.

**Query Parameters:**
- `match_type`: 5v5, 7v7, or 11v11
- `city`: Filter by city
- `status`: open, full, in_progress, completed, cancelled

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "host": {...},
    "turf": {...},
    "match_type": "5v5",
    "max_players": 10,
    "current_players": 7,
    "status": "open",
    "cost_per_player": 150.00,
    "slots_remaining": 3,
    ...
  }
]
```

### GET /matches/{id}/
Get detailed information about a specific match.

### POST /matches/create/
Create a new match. (Authenticated)

**Request Body:**
```json
{
  "turf": 1,
  "slot": 5,
  "match_type": "5v5",
  "max_players": 10,
  "cost_per_player": 150.00,
  "description": "Friendly match"
}
```

### POST /matches/{id}/join/
Join an existing match. (Authenticated)

**Request Body:**
```json
{
  "payment_id": "optional_payment_id"
}
```

### POST /matches/{id}/leave/
Leave a match. (Authenticated)

### GET /matches/my-matches/
Get matches for the current user. (Authenticated)

**Query Parameters:**
- `status`: Filter by match status

### POST /matches/availability/
Submit player availability for smart matching. (Authenticated)

**Request Body:**
```json
{
  "available_slots": [
    {
      "date": "2025-12-04",
      "start_time": "18:00",
      "end_time": "20:00"
    }
  ],
  "match_type_preference": "5v5"
}
```

### POST /matches/find-best-slot/
Find the best time slot based on player availability. (Authenticated)

**Request Body:**
```json
{
  "match_type": "5v5",
  "city": "Mumbai",
  "min_players": 6,
  "auto_create": true
}
```

**Response:** `200 OK`
```json
{
  "message": "Best slot found",
  "best_slot": {
    "date": "2025-12-04",
    "start_time": "18:00",
    "end_time": "19:00",
    "available_players": 8,
    "turf_id": 3
  },
  "match": {...}  // If auto_create is true
}
```

## Notifications

### GET /notifications/
List all notifications for the current user. (Authenticated)

### POST /notifications/{id}/read/
Mark a notification as read. (Authenticated)

### POST /notifications/mark-all-read/
Mark all notifications as read. (Authenticated)

## Ratings

### POST /ratings/submit/
Submit a rating for a player after a match. (Authenticated)

**Request Body:**
```json
{
  "match": 1,
  "rated_player": 5,
  "score": 4,
  "comment": "Great teammate!"
}
```

### GET /ratings/player/{id}/
Get all ratings for a specific player. (Authenticated)

## WebSocket Endpoints

### ws://localhost:8000/ws/match/{match_id}/?token={access_token}

**Message Types:**

**Send Chat Message:**
```json
{
  "type": "chat_message",
  "message": "Hello everyone!"
}
```

**Receive Chat Message:**
```json
{
  "type": "chat_message",
  "message": "Hello everyone!",
  "user_id": 1,
  "username": "john_doe"
}
```

**Player Joined:**
```json
{
  "type": "player_joined",
  "user_id": 2,
  "username": "jane_doe"
}
```

**Player Left:**
```json
{
  "type": "player_left",
  "user_id": 2,
  "username": "jane_doe"
}
```

**Match Update:**
```json
{
  "type": "match_update",
  "data": {
    "current_players": 8,
    "status": "full"
  }
}
```

## Error Responses

All endpoints may return the following error responses:

**400 Bad Request**
```json
{
  "error": "Error message"
}
```

**401 Unauthorized**
```json
{
  "detail": "Authentication credentials were not provided."
}
```

**404 Not Found**
```json
{
  "error": "Resource not found"
}
```

**500 Internal Server Error**
```json
{
  "error": "Internal server error"
}
```
