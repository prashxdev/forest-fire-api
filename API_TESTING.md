# 🧪 API TESTING GUIDE

Complete guide to test all API endpoints.

## 🌐 BASE URL

**Local Testing:**
```
http://localhost:5000
```

**Production (Render):**
```
https://your-app-name.onrender.com
```

---

## 📡 ENDPOINTS & EXAMPLES

### 1. Health Check

**GET** `/api/health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-02-11T10:30:00",
  "version": "1.0.0"
}
```

**Test:**
```bash
curl https://your-api-url.onrender.com/api/health
```

---

### 2. Drone Status

**GET** `/api/drone/status`

**Response:**
```json
{
  "success": true,
  "data": {
    "battery": 87,
    "location": {
      "latitude": 23.2599,
      "longitude": 77.4126,
      "altitude": 120
    },
    "speed": 15,
    "status": "active",
    "gps_signal": "strong",
    "camera_status": "recording",
    "flight_time_minutes": 25.5,
    "model": "DJI Mavic 3 Enterprise",
    "specifications": {
      "camera": "20MP, 4K Video, Thermal Imaging",
      "max_flight_time": "45 minutes",
      "max_altitude": "6000m",
      "transmission_range": "15km"
    }
  }
}
```

**JavaScript:**
```javascript
fetch('https://your-api-url.onrender.com/api/drone/status')
  .then(res => res.json())
  .then(data => console.log(data));
```

---

### 3. Drone Command

**POST** `/api/drone/command`

**Request Body:**
```json
{
  "command": "start_mission"
}
```

**Commands:**
- `start_mission` - Start patrol mission
- `return_to_base` - Return drone to base
- `emergency_land` - Emergency landing
- `hover` - Hover at current position

**Response:**
```json
{
  "success": true,
  "message": "Mission started successfully",
  "drone_status": "active"
}
```

**cURL:**
```bash
curl -X POST https://your-api-url.onrender.com/api/drone/command \
  -H "Content-Type: application/json" \
  -d '{"command": "start_mission"}'
```

**JavaScript:**
```javascript
fetch('https://your-api-url.onrender.com/api/drone/command', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ command: 'start_mission' })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

---

### 4. Live Detection

**GET** `/api/detections/live`

**Response:**
```json
{
  "success": true,
  "data": {
    "timestamp": "2024-02-11T10:30:45",
    "location": {
      "latitude": 23.2605,
      "longitude": 77.4130
    },
    "has_detection": true,
    "confidence": 0.94,
    "detection_type": "fire",
    "severity": "high",
    "temperature": 65.5,
    "wind_speed": 12,
    "camera_angle": 145
  }
}
```

---

### 5. Detection History

**GET** `/api/detections/history`

**Query Parameters:**
- `page` - Page number (default: 1)
- `per_page` - Items per page (default: 10)
- `severity` - Filter by severity (low/medium/high/critical)
- `status` - Filter by status (new/verified/false_alarm/under_investigation)

**Examples:**
```
/api/detections/history
/api/detections/history?page=2
/api/detections/history?severity=critical
/api/detections/history?status=verified&page=1&per_page=20
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "timestamp": "2024-02-11T10:25:30",
      "latitude": 23.2599,
      "longitude": 77.4126,
      "confidence": 0.92,
      "severity": "high",
      "status": "verified",
      "image_url": "/images/detection_123.jpg",
      "temperature": 68.5,
      "wind_speed": 10.5
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 45,
    "total_pages": 5
  }
}
```

---

### 6. Detection Summary

**GET** `/api/detections/summary`

**Response:**
```json
{
  "success": true,
  "data": {
    "total_detections": 127,
    "detections_today": 8,
    "critical_alerts": 3,
    "false_alarms": 12,
    "area_covered_km2": 125.5,
    "flights_today": 5,
    "system_uptime_hours": 18
  }
}
```

---

### 7. Weather Data

**GET** `/api/weather`

**Response:**
```json
{
  "success": true,
  "data": {
    "temperature": 32,
    "humidity": 45,
    "wind_speed": 12,
    "wind_direction": "NE",
    "visibility": "good",
    "conditions": "Clear",
    "fire_risk": "medium",
    "timestamp": "2024-02-11T10:30:00"
  }
}
```

**Fire Risk Levels:**
- `low` - Low fire risk
- `medium` - Moderate fire risk
- `high` - High fire risk
- `critical` - Critical fire risk

---

### 8. Analytics

**GET** `/api/analytics`

**Response:**
```json
{
  "success": true,
  "data": {
    "detections_timeline": [
      { "date": "2024-02-05", "count": 5 },
      { "date": "2024-02-06", "count": 8 },
      { "date": "2024-02-07", "count": 3 }
    ],
    "severity_distribution": [
      { "severity": "low", "count": 12 },
      { "severity": "medium", "count": 18 },
      { "severity": "high", "count": 8 },
      { "severity": "critical", "count": 3 }
    ],
    "time_distribution": [
      { "hour": "0:00", "count": 2 },
      { "hour": "1:00", "count": 1 }
    ],
    "confidence_scores": [
      { "range": "70-80%", "count": 8 },
      { "range": "80-90%", "count": 15 },
      { "range": "90-95%", "count": 22 },
      { "range": "95-100%", "count": 35 }
    ]
  }
}
```

---

### 9. Configure Alerts

**POST** `/api/alerts/configure`

**Request Body:**
```json
{
  "email_enabled": true,
  "sms_enabled": true,
  "push_enabled": true,
  "email_addresses": ["admin@example.com"],
  "phone_numbers": ["+919876543210"],
  "threshold": 0.85
}
```

**Response:**
```json
{
  "success": true,
  "message": "Alert settings updated successfully",
  "settings": { ... }
}
```

---

### 10. Send Emergency Alert

**POST** `/api/alerts/send`

**Request Body:**
```json
{
  "message": "Critical fire detected in Zone A3"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Alert sent successfully"
}
```

---

### 11. Get Settings

**GET** `/api/settings`

**Response:**
```json
{
  "success": true,
  "data": {
    "ai_model": {
      "name": "YOLOv8",
      "version": "8.0.0",
      "confidence_threshold": 0.75,
      "classes": ["fire", "smoke", "normal"]
    },
    "drone_config": {
      "max_altitude": 500,
      "cruise_speed": 15,
      "patrol_area_radius": 5
    },
    "alert_preferences": {
      "email_enabled": true,
      "sms_enabled": true,
      "push_enabled": true
    }
  }
}
```

---

### 12. Update Settings

**POST** `/api/settings`

**Request Body:**
```json
{
  "ai_model": {
    "confidence_threshold": 0.80
  },
  "drone_config": {
    "max_altitude": 600
  }
}
```

**Response:**
```json
{
  "success": true,
  "message": "Settings updated successfully",
  "data": { ... }
}
```

---

## 🔌 WebSocket Events

Connect to WebSocket for real-time updates:

```javascript
import { io } from 'socket.io-client';

const socket = io('https://your-api-url.onrender.com');

// Connection events
socket.on('connect', () => {
  console.log('Connected to API');
});

socket.on('disconnect', () => {
  console.log('Disconnected from API');
});

// Real-time updates
socket.on('drone_update', (data) => {
  console.log('Drone update:', data);
  // Update UI with drone position, battery, etc.
});

socket.on('fire_detected', (data) => {
  console.log('Fire detected!', data);
  // Show alert in UI
});

socket.on('emergency_alert', (data) => {
  console.log('Emergency:', data);
  // Show critical alert
});

// Request manual update
socket.emit('request_update');
```

---

## 🧪 TESTING TOOLS

### 1. Browser
Simply open URLs in browser for GET requests.

### 2. cURL (Command Line)
```bash
# GET request
curl https://your-api-url.onrender.com/api/drone/status

# POST request
curl -X POST https://your-api-url.onrender.com/api/drone/command \
  -H "Content-Type: application/json" \
  -d '{"command": "start_mission"}'
```

### 3. Postman
1. Download from postman.com
2. Create new request
3. Enter URL and method
4. Add body for POST requests
5. Click Send

### 4. JavaScript (Fetch)
```javascript
// GET
fetch('https://your-api-url.onrender.com/api/drone/status')
  .then(res => res.json())
  .then(data => console.log(data));

// POST
fetch('https://your-api-url.onrender.com/api/drone/command', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ command: 'start_mission' })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

---

## 🎯 QUICK TEST SCRIPT

Save this as `test_api.html` and open in browser:

```html
<!DOCTYPE html>
<html>
<head>
  <title>API Tester</title>
</head>
<body>
  <h1>Forest Fire API Tester</h1>
  <button onclick="testDroneStatus()">Test Drone Status</button>
  <button onclick="testLiveDetection()">Test Live Detection</button>
  <button onclick="testWeather()">Test Weather</button>
  <pre id="output"></pre>

  <script>
    const API_URL = 'https://your-api-url.onrender.com';

    async function testDroneStatus() {
      const res = await fetch(`${API_URL}/api/drone/status`);
      const data = await res.json();
      document.getElementById('output').textContent = JSON.stringify(data, null, 2);
    }

    async function testLiveDetection() {
      const res = await fetch(`${API_URL}/api/detections/live`);
      const data = await res.json();
      document.getElementById('output').textContent = JSON.stringify(data, null, 2);
    }

    async function testWeather() {
      const res = await fetch(`${API_URL}/api/weather`);
      const data = await res.json();
      document.getElementById('output').textContent = JSON.stringify(data, null, 2);
    }
  </script>
</body>
</html>
```

---

## ✅ TESTING CHECKLIST

- [ ] Health check responds
- [ ] Drone status returns data
- [ ] Live detection works
- [ ] Detection history with pagination
- [ ] Weather data loads
- [ ] Analytics returns charts data
- [ ] Drone commands work
- [ ] WebSocket connects
- [ ] All CORS enabled
- [ ] No errors in console

---

**🎉 Happy Testing!**
