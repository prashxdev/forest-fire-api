# 🔥 AI Forest Fire Detection API

Complete REST API for AI-powered forest fire detection system using drones.

## 🚀 Features

- **Real-time Fire Detection**: Live detection endpoint with confidence scores
- **Drone Monitoring**: Track drone status, battery, GPS location
- **Weather Integration**: Current weather data and fire risk calculation
- **Detection History**: Paginated history with filtering options
- **Analytics Dashboard**: Charts and statistics
- **WebSocket Support**: Real-time updates via Socket.IO
- **Alert System**: Configurable alerts and emergency notifications

## 📋 API Endpoints

### Drone Operations
- `GET /api/drone/status` - Get current drone status
- `POST /api/drone/command` - Send commands (start_mission, return_to_base, emergency_land)

### Fire Detections
- `GET /api/detections/live` - Get live detection data
- `GET /api/detections/history` - Get detection history (paginated)
- `GET /api/detections/summary` - Get summary statistics

### Weather & Analytics
- `GET /api/weather` - Current weather and fire risk
- `GET /api/analytics` - Analytics data for charts

### Alerts & Settings
- `POST /api/alerts/configure` - Configure alert settings
- `POST /api/alerts/send` - Send emergency alert
- `GET /api/settings` - Get system settings
- `POST /api/settings` - Update settings

### Health
- `GET /api/health` - API health check
- `GET /` - API documentation

## 🛠️ Technology Stack

- **Framework**: Flask 3.0
- **Real-time**: Socket.IO
- **Database**: SQLite
- **CORS**: Enabled for frontend integration
- **Server**: Gunicorn + Eventlet

## 📦 Installation (Local Testing)

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Steps

1. **Clone or download the project**
```bash
cd forest-fire-api
```

2. **Create virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the API**
```bash
python app.py
```

5. **Test the API**
Open browser: `http://localhost:5000`

You should see API documentation.

### Test Endpoints
```bash
# Get drone status
curl http://localhost:5000/api/drone/status

# Get live detection
curl http://localhost:5000/api/detections/live

# Get weather
curl http://localhost:5000/api/weather
```

## 🌐 DEPLOYMENT TO RENDER.COM (Recommended)

### Step 1: Prepare Your Code

1. Make sure all files are in a folder:
```
forest-fire-api/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Step 2: Upload to GitHub

**Option A: Using GitHub Website (Easiest)**

1. Go to [github.com](https://github.com) and sign up/login
2. Click "+" icon → "New repository"
3. Name it: `forest-fire-api`
4. Click "Create repository"
5. Click "uploading an existing file"
6. Drag all your files (app.py, requirements.txt, etc.)
7. Click "Commit changes"

**Option B: Using Git Command Line**

```bash
# Install Git first from git-scm.com

# Initialize repository
git init
git add .
git commit -m "Initial commit"

# Create repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/forest-fire-api.git
git branch -M main
git push -u origin main
```

### Step 3: Deploy on Render

1. **Go to [render.com](https://render.com)**
2. Click **"Sign Up"** (use GitHub account for easy integration)
3. Click **"New +"** → **"Web Service"**
4. Click **"Connect GitHub"** and authorize Render
5. Select your **"forest-fire-api"** repository
6. Fill in the form:
   - **Name**: `forest-fire-api` (or any name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --worker-class eventlet -w 1 app:app`
   - **Instance Type**: `Free`
7. Click **"Create Web Service"**

### Step 4: Wait for Deployment

- Render will build and deploy your API (takes 2-5 minutes)
- You'll get a URL like: `https://forest-fire-api.onrender.com`

### Step 5: Test Your Live API

```bash
# Replace with your actual URL
curl https://forest-fire-api.onrender.com/api/health
```

### Step 6: Connect to Your Frontend

In your frontend (the app you created), update the API URL:

```javascript
// Change from
const API_URL = 'http://localhost:5000';

// To
const API_URL = 'https://forest-fire-api.onrender.com';
```

## ⚙️ Environment Variables (Optional)

If you need to set environment variables on Render:

1. Go to your service dashboard on Render
2. Click "Environment" tab
3. Add variables like:
   - `FLASK_ENV=production`
   - `SECRET_KEY=your-secret-key`

## 🔧 WebSocket Connection

Your frontend can connect to WebSocket for real-time updates:

```javascript
import { io } from 'socket.io-client';

const socket = io('https://forest-fire-api.onrender.com');

socket.on('connect', () => {
  console.log('Connected to API');
});

socket.on('drone_update', (data) => {
  console.log('Drone update:', data);
});

socket.on('fire_detected', (data) => {
  console.log('Fire detected!', data);
});
```

## 📊 Database

The API uses SQLite database (`fire_detection.db`) which is automatically created on first run.

**Tables:**
- `detections` - Fire detection records
- `drone_logs` - Drone flight logs

## 🧪 Testing API Endpoints

### Using cURL

```bash
# Get drone status
curl https://your-api-url.onrender.com/api/drone/status

# Send drone command
curl -X POST https://your-api-url.onrender.com/api/drone/command \
  -H "Content-Type: application/json" \
  -d '{"command": "start_mission"}'

# Get detections
curl https://your-api-url.onrender.com/api/detections/history?page=1&per_page=10
```

### Using Postman

1. Download [Postman](https://www.postman.com/downloads/)
2. Create new request
3. Enter URL: `https://your-api-url.onrender.com/api/drone/status`
4. Click "Send"

## 🐛 Troubleshooting

### API not responding
- Check if service is active on Render dashboard
- First request may take 30-60 seconds (free tier sleeps after inactivity)

### CORS errors
- Make sure CORS is enabled in app.py (it is by default)
- Check frontend is using correct API URL

### Database errors
- Database is reset when service restarts
- Use external database (PostgreSQL) for persistent data (upgrade needed)

### WebSocket not connecting
- Ensure you're using the correct URL (https, not http)
- Check browser console for errors

## 📈 Wake Up Service (Prevent Sleep)

Free tier sleeps after 15 minutes. To keep it awake during presentation:

**Option 1: Manual ping**
Just open the API URL 5 minutes before presentation.

**Option 2: Use UptimeRobot (Free)**
1. Go to [uptimerobot.com](https://uptimerobot.com)
2. Add your API URL as monitor
3. It will ping every 5 minutes (keeps it awake)

## 🔐 Security Notes

This is a demo/college project API. For production:
- Add authentication (JWT tokens)
- Use environment variables for secrets
- Implement rate limiting
- Use HTTPS only
- Validate all inputs

## 📱 Connect to Your Frontend

Update your frontend code to use this API:

```javascript
const API_BASE_URL = 'https://forest-fire-api.onrender.com';

// Fetch drone status
fetch(`${API_BASE_URL}/api/drone/status`)
  .then(res => res.json())
  .then(data => console.log(data));

// Fetch live detection
fetch(`${API_BASE_URL}/api/detections/live`)
  .then(res => res.json())
  .then(data => console.log(data));
```

## 🎓 Project Details

**Project**: AI Forest Fire Detection System
**Technology**: Drone-based monitoring with YOLOv8
**Team**: VIT Bhopal University
**Purpose**: Engineering Project in Community Service (EPICS)

## 📞 Support

If you encounter issues:
1. Check Render logs (Dashboard → Logs tab)
2. Verify all files are uploaded correctly
3. Ensure requirements.txt has all dependencies
4. Check Python version compatibility

## 📝 License

This is a college project for educational purposes.

## 🚀 Quick Start Summary

1. Upload code to GitHub
2. Sign up on Render.com
3. Connect GitHub repo
4. Deploy (automatic)
5. Get API URL
6. Update frontend with URL
7. Done! ✅

**Your API will be live at**: `https://your-app-name.onrender.com`

---

Made with ❤️ for AI Forest Fire Detection Project
