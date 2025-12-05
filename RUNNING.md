# Running the Application

## Development Mode (Without WebSockets)

For development and testing the REST API, use the standard Django server:

```bash
cd "/home/acer/new folder/football_app"
source venv/bin/activate
python manage.py runserver
```

This will run at **http://localhost:8000** without WebSocket support.

## Production Mode (With WebSockets)

For WebSocket support (real-time chat), you need to:

1. **Uncomment Daphne** in `config/settings.py`:
```python
INSTALLED_APPS = [
    'daphne',  # Uncomment this line
    ...
]
```

2. **Start Redis** (required for Channels):
```bash
redis-server
```

3. **Run with Daphne**:
```bash
daphne -b 0.0.0.0 -p 8000 config.asgi:application
```

## Frontend

```bash
cd "/home/acer/new folder/frontend"
npm run dev
```

Frontend runs at **http://localhost:5173**

## Quick Start (Development)

**Terminal 1 - Backend:**
```bash
cd "/home/acer/new folder/football_app"
source venv/bin/activate
python manage.py runserver
```

**Terminal 2 - Frontend:**
```bash
cd "/home/acer/new folder/frontend"
npm run dev
```

Then open: **http://localhost:5173**

## Note

- **Development**: Use `python manage.py runserver` (no WebSockets, but simpler)
- **Production/Testing WebSockets**: Use Daphne + Redis (full real-time features)

The REST API works perfectly in both modes. WebSockets are only needed for the real-time match lobby chat feature.
