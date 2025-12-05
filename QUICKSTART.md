# Quick Start Guide - Play Football With Strangers

## ✅ What's Already Done
- ✅ Virtual environment created
- ✅ All Python dependencies installed
- ✅ All npm dependencies installed
- ✅ .env file created

## 🔧 Setup PostgreSQL Database (Manual Steps Required)

### Step 1: Create Database and User
Run these commands in your terminal:

```bash
# Enter PostgreSQL as postgres user
sudo -u postgres psql

# Inside PostgreSQL prompt, run:
CREATE DATABASE football_db;
CREATE USER football_user WITH PASSWORD 'football123';
GRANT ALL PRIVILEGES ON DATABASE football_db TO football_user;

# For PostgreSQL 15+, also run:
\c football_db
GRANT ALL ON SCHEMA public TO football_user;

# Exit PostgreSQL
\q
```

### Step 2: Run Django Migrations

```bash
cd "/home/acer/new folder/football_app"
./venv/bin/python manage.py makemigrations
./venv/bin/python manage.py migrate
```

### Step 3: Create Django Superuser (Optional)

```bash
./venv/bin/python manage.py createsuperuser
```

### Step 4: Start Backend Server

```bash
# Terminal 1 - Django Backend
cd "/home/acer/new folder/football_app"
./venv/bin/python manage.py runserver
```

Backend will run at: **http://localhost:8000**

### Step 5: Start Frontend Server

```bash
# Terminal 2 - React Frontend
cd "/home/acer/new folder/frontend"
npm run dev
```

Frontend will run at: **http://localhost:5173**

## 🚀 Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/admin/

## 📝 Test the Application

1. Open http://localhost:5173
2. Click "Sign Up" to create an account
3. Fill in your details with player profile
4. Login with your credentials
5. Browse turfs and matches!

## ⚠️ Troubleshooting

### Database Connection Issues
If you get "password authentication failed", update the `.env` file:
```bash
# Edit /home/acer/new folder/football_app/.env
# Change DB_PASSWORD to match your PostgreSQL password
```

### Port Already in Use
If port 8000 or 5173 is busy:
```bash
# For Django (use different port)
./venv/bin/python manage.py runserver 8001

# For React (edit vite.config.js to change port)
```

### Redis Not Running (for WebSockets)
```bash
# Start Redis
sudo systemctl start redis
# or
redis-server
```

## 📚 Next Steps

1. **Populate Sample Data**: Create some turfs and matches through Django admin
2. **Test Real-time Chat**: Join a match and test WebSocket chat
3. **Test Smart Matching**: Submit availability and run find-best-slot
4. **Customize**: Modify colors in `tailwind.config.js`

## 🎯 Quick Commands Reference

```bash
# Backend
cd "/home/acer/new folder/football_app"
./venv/bin/python manage.py runserver          # Start server
./venv/bin/python manage.py createsuperuser    # Create admin
./venv/bin/python manage.py shell              # Django shell

# Frontend  
cd "/home/acer/new folder/frontend"
npm run dev                                     # Start dev server
npm run build                                   # Build for production
```

Enjoy building your football matching platform! ⚽
