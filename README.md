# Play Football With Strangers

A full-stack web application for organizing football matches with strangers, featuring turf booking, smart availability matching, and real-time updates.

## 🚀 Features

### Core Features
- **User Authentication**: JWT-based authentication with signup/login
- **Player Profiles**: Skill levels, preferred positions, ratings
- **Turf Management**: Browse turfs with photos, amenities, and pricing
- **Match Creation & Joining**: Create or join 5v5, 7v7, or 11v11 matches
- **Smart Matching Engine**: Automatically find the best time slot based on player availability
- **Real-time Chat**: WebSocket-powered match lobby chat
- **Payment Integration**: Mock payment service (ready for Razorpay/Stripe integration)
- **Rating System**: Rate teammates after matches to update skill scores
- **Notifications**: Real-time notifications for match events

### Technical Features
- **Backend**: Django REST Framework with PostgreSQL
- **Frontend**: React 18 with Redux Toolkit and Tailwind CSS
- **Real-time**: Django Channels with WebSocket support
- **Authentication**: JWT tokens with automatic refresh
- **API**: RESTful API with comprehensive endpoints

## 📁 Project Structure

```
football_app/                 # Backend Django project
├── config/                   # Django configuration
├── apps/                     # Django apps
│   ├── authentication/       # User authentication
│   ├── turfs/               # Turf management
│   ├── matches/             # Match management
│   ├── notifications/       # Notifications
│   └── ratings/             # Rating system
├── services/                # Business logic services
│   ├── matching_engine.py   # Smart matching algorithm
│   ├── slot_availability.py # Slot management
│   ├── payment_service.py   # Payment handling
│   └── notification_service.py # Notification service
└── requirements.txt

frontend/                     # React frontend
├── src/
│   ├── components/          # React components
│   ├── pages/               # Page components
│   ├── services/            # API services
│   ├── store/               # Redux store
│   └── App.jsx
├── package.json
└── vite.config.js
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+
- Redis (for WebSocket support)

### Backend Setup

1. **Create virtual environment**
```bash
cd football_app
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your database credentials
```

4. **Create PostgreSQL database**
```bash
psql -U postgres
CREATE DATABASE football_db;
\q
```

5. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Start Redis** (for WebSocket support)
```bash
redis-server
```

8. **Run development server**
```bash
python manage.py runserver
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Install dependencies**
```bash
cd frontend
npm install
```

2. **Start development server**
```bash
npm run dev
```

Frontend will be available at `http://localhost:5173`

## 📚 API Documentation

### Authentication Endpoints

#### Register
```http
POST /api/auth/register/
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123",
  "password2": "securepass123",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "profile": {
    "skill_level": "intermediate",
    "preferred_position": "midfielder"
  }
}
```

#### Login
```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepass123"
}

Response:
{
  "user": {...},
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Match Endpoints

#### List Matches
```http
GET /api/matches/?match_type=5v5&city=Mumbai&status=open
```

#### Create Match
```http
POST /api/matches/create/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "turf": 1,
  "slot": 5,
  "match_type": "5v5",
  "max_players": 10,
  "cost_per_player": 150.00,
  "description": "Friendly match"
}
```

#### Join Match
```http
POST /api/matches/{match_id}/join/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "payment_id": "pay_abc123"
}
```

#### Find Best Slot (Smart Matching)
```http
POST /api/matches/find-best-slot/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "match_type": "5v5",
  "city": "Mumbai",
  "min_players": 6,
  "auto_create": true
}
```

### Turf Endpoints

#### List Turfs
```http
GET /api/turfs/?city=Mumbai&size=5v5&min_price=1000&max_price=3000
```

#### Get Turf Details
```http
GET /api/turfs/{turf_id}/
```

#### Get Available Slots
```http
GET /api/turfs/{turf_id}/slots/?date=2025-12-04
```

### WebSocket Connection

```javascript
const ws = new WebSocket('ws://localhost:8000/ws/match/{match_id}/?token={access_token}');

// Send message
ws.send(JSON.stringify({
  type: 'chat_message',
  message: 'Hello everyone!'
}));

// Receive messages
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log(data);
};
```

## 🧠 Smart Matching Algorithm

The matching engine finds the best time slot for a group of players:

1. **Collect Availability**: Players submit their available time ranges
2. **Normalize to Blocks**: Convert ranges to fixed 30/60-minute blocks
3. **Count Overlaps**: Count how many players are available for each block
4. **Rank Blocks**: Sort blocks by player count (descending)
5. **Check Turf Availability**: Find available turfs for top-ranked blocks
6. **Create Match**: Auto-create match and notify players

**Example**:
```python
from services.matching_engine import MatchingEngine

engine = MatchingEngine(block_duration_minutes=60)
best_slot = engine.find_best_slot(match_type='5v5', city='Mumbai', min_players=6)

if best_slot:
    match = engine.create_auto_match(best_slot)
```

## 🎨 Frontend Architecture

### State Management (Redux Toolkit)
- **authSlice**: User authentication state
- **matchSlice**: Match data and operations
- **turfSlice**: Turf listings
- **notificationSlice**: Real-time notifications

### API Services
- **authService**: Authentication operations
- **matchService**: Match CRUD operations
- **turfService**: Turf browsing
- **websocket**: Real-time WebSocket client

## 🚀 Deployment

### Backend Deployment (Production)

1. **Update settings for production**
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
```

2. **Collect static files**
```bash
python manage.py collectstatic
```

3. **Use production WSGI server** (Gunicorn)
```bash
pip install gunicorn
gunicorn config.wsgi:application
```

4. **Use Daphne for WebSocket support**
```bash
daphne -b 0.0.0.0 -p 8000 config.asgi:application
```

### Frontend Deployment

1. **Build for production**
```bash
npm run build
```

2. **Deploy dist folder** to static hosting (Netlify, Vercel, etc.)

## 🔧 Environment Variables

### Backend (.env)
```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=localhost,yourdomain.com

DB_NAME=football_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

REDIS_HOST=localhost
REDIS_PORT=6379

JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=1440

CORS_ALLOWED_ORIGINS=https://yourdomain.com
```

### Frontend (.env)
```
VITE_API_URL=https://api.yourdomain.com/api
VITE_WS_URL=wss://api.yourdomain.com
```

## 📝 License

MIT License

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or support, please open an issue on GitHub.
