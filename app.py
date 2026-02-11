from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_socketio import SocketIO, emit
from datetime import datetime, timedelta
import random
import json
import sqlite3
from threading import Thread
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication
socketio = SocketIO(app, cors_allowed_origins="*")

# Database initialization
def init_db():
    conn = sqlite3.connect('fire_detection.db')
    c = conn.cursor()
    
    # Create detections table
    c.execute('''CREATE TABLE IF NOT EXISTS detections
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  timestamp TEXT,
                  latitude REAL,
                  longitude REAL,
                  confidence REAL,
                  severity TEXT,
                  status TEXT,
                  image_url TEXT,
                  temperature REAL,
                  wind_speed REAL)''')
    
    # Create drone_logs table
    c.execute('''CREATE TABLE IF NOT EXISTS drone_logs
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  timestamp TEXT,
                  latitude REAL,
                  longitude REAL,
                  altitude REAL,
                  battery REAL,
                  status TEXT)''')
    
    conn.commit()
    conn.close()

init_db()

# Simulated drone state
drone_state = {
    "battery": 87,
    "latitude": 23.2599,  # Bhopal coordinates
    "longitude": 77.4126,
    "altitude": 120,
    "speed": 15,
    "status": "active",
    "gps_signal": "strong",
    "camera_status": "recording",
    "flight_time": 0,
    "model": "DJI Mavic 3 Enterprise"
}

# Simulated weather data
weather_data = {
    "temperature": 32,
    "humidity": 45,
    "wind_speed": 12,
    "wind_direction": "NE",
    "visibility": "good",
    "timestamp": datetime.now().isoformat()
}

# ==================== DRONE ENDPOINTS ====================

@app.route('/api/drone/status', methods=['GET'])
def get_drone_status():
    """Get current drone status"""
    return jsonify({
        "success": True,
        "data": {
            "battery": drone_state["battery"],
            "location": {
                "latitude": drone_state["latitude"],
                "longitude": drone_state["longitude"],
                "altitude": drone_state["altitude"]
            },
            "speed": drone_state["speed"],
            "status": drone_state["status"],
            "gps_signal": drone_state["gps_signal"],
            "camera_status": drone_state["camera_status"],
            "flight_time_minutes": drone_state["flight_time"],
            "model": drone_state["model"],
            "specifications": {
                "camera": "20MP, 4K Video, Thermal Imaging",
                "max_flight_time": "45 minutes",
                "max_altitude": "6000m",
                "transmission_range": "15km"
            }
        }
    })

@app.route('/api/drone/command', methods=['POST'])
def drone_command():
    """Send command to drone"""
    data = request.json
    command = data.get('command')
    
    if command == 'start_mission':
        drone_state['status'] = 'active'
        message = 'Mission started successfully'
    elif command == 'return_to_base':
        drone_state['status'] = 'returning'
        message = 'Drone returning to base'
    elif command == 'emergency_land':
        drone_state['status'] = 'landing'
        message = 'Emergency landing initiated'
    elif command == 'hover':
        drone_state['status'] = 'hovering'
        message = 'Drone hovering'
    else:
        return jsonify({"success": False, "message": "Unknown command"}), 400
    
    return jsonify({
        "success": True,
        "message": message,
        "drone_status": drone_state['status']
    })

# ==================== DETECTION ENDPOINTS ====================

@app.route('/api/detections/live', methods=['GET'])
def get_live_detection():
    """Get current live detection data"""
    # Simulate random fire detection (20% chance)
    has_fire = random.random() < 0.2
    
    detection = {
        "timestamp": datetime.now().isoformat(),
        "location": {
            "latitude": drone_state["latitude"] + random.uniform(-0.01, 0.01),
            "longitude": drone_state["longitude"] + random.uniform(-0.01, 0.01)
        },
        "has_detection": has_fire,
        "confidence": random.uniform(0.75, 0.99) if has_fire else 0,
        "detection_type": random.choice(["fire", "smoke"]) if has_fire else "normal",
        "severity": random.choice(["low", "medium", "high", "critical"]) if has_fire else "normal",
        "temperature": weather_data["temperature"] + (random.uniform(10, 50) if has_fire else 0),
        "wind_speed": weather_data["wind_speed"],
        "camera_angle": random.randint(0, 360)
    }
    
    # Save to database if fire detected
    if has_fire:
        save_detection(detection)
    
    return jsonify({
        "success": True,
        "data": detection
    })

@app.route('/api/detections/history', methods=['GET'])
def get_detection_history():
    """Get historical detections with pagination"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    severity = request.args.get('severity', None)
    status = request.args.get('status', None)
    
    conn = sqlite3.connect('fire_detection.db')
    c = conn.cursor()
    
    query = "SELECT * FROM detections"
    conditions = []
    params = []
    
    if severity:
        conditions.append("severity = ?")
        params.append(severity)
    if status:
        conditions.append("status = ?")
        params.append(status)
    
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    query += " ORDER BY id DESC LIMIT ? OFFSET ?"
    params.extend([per_page, (page - 1) * per_page])
    
    c.execute(query, params)
    rows = c.fetchall()
    
    detections = []
    for row in rows:
        detections.append({
            "id": row[0],
            "timestamp": row[1],
            "latitude": row[2],
            "longitude": row[3],
            "confidence": row[4],
            "severity": row[5],
            "status": row[6],
            "image_url": row[7],
            "temperature": row[8],
            "wind_speed": row[9]
        })
    
    # Get total count
    count_query = "SELECT COUNT(*) FROM detections"
    if conditions:
        count_query += " WHERE " + " AND ".join(conditions[:-2])  # Remove LIMIT params
    c.execute(count_query, params[:-2] if conditions else [])
    total = c.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        "success": True,
        "data": detections,
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    })

@app.route('/api/detections/summary', methods=['GET'])
def get_detection_summary():
    """Get detection summary for dashboard"""
    conn = sqlite3.connect('fire_detection.db')
    c = conn.cursor()
    
    # Get today's detections
    today = datetime.now().date().isoformat()
    c.execute("SELECT COUNT(*) FROM detections WHERE date(timestamp) = ?", (today,))
    today_count = c.fetchone()[0]
    
    # Get total detections
    c.execute("SELECT COUNT(*) FROM detections")
    total_count = c.fetchone()[0]
    
    # Get critical detections
    c.execute("SELECT COUNT(*) FROM detections WHERE severity = 'critical'")
    critical_count = c.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        "success": True,
        "data": {
            "total_detections": total_count,
            "detections_today": today_count,
            "critical_alerts": critical_count,
            "false_alarms": random.randint(5, 15),
            "area_covered_km2": round(random.uniform(50, 150), 2),
            "flights_today": random.randint(3, 8),
            "system_uptime_hours": random.randint(12, 24)
        }
    })

# ==================== WEATHER ENDPOINTS ====================

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """Get current weather data"""
    return jsonify({
        "success": True,
        "data": {
            "temperature": weather_data["temperature"],
            "humidity": weather_data["humidity"],
            "wind_speed": weather_data["wind_speed"],
            "wind_direction": weather_data["wind_direction"],
            "visibility": weather_data["visibility"],
            "conditions": "Clear",
            "fire_risk": calculate_fire_risk(),
            "timestamp": weather_data["timestamp"]
        }
    })

def calculate_fire_risk():
    """Calculate fire risk based on weather"""
    temp = weather_data["temperature"]
    humidity = weather_data["humidity"]
    wind = weather_data["wind_speed"]
    
    risk_score = (temp / 2) + ((100 - humidity) / 2) + (wind * 2)
    
    if risk_score > 80:
        return "critical"
    elif risk_score > 60:
        return "high"
    elif risk_score > 40:
        return "medium"
    else:
        return "low"

# ==================== ANALYTICS ENDPOINTS ====================

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get analytics data for charts"""
    conn = sqlite3.connect('fire_detection.db')
    c = conn.cursor()
    
    # Detections over time (last 7 days)
    detections_timeline = []
    for i in range(7):
        date = (datetime.now() - timedelta(days=i)).date().isoformat()
        c.execute("SELECT COUNT(*) FROM detections WHERE date(timestamp) = ?", (date,))
        count = c.fetchone()[0]
        detections_timeline.append({
            "date": date,
            "count": count
        })
    
    # Severity distribution
    c.execute("SELECT severity, COUNT(*) FROM detections GROUP BY severity")
    severity_dist = [{"severity": row[0], "count": row[1]} for row in c.fetchall()]
    
    # Time of day distribution
    time_dist = [
        {"hour": f"{h}:00", "count": random.randint(0, 5)} for h in range(24)
    ]
    
    conn.close()
    
    return jsonify({
        "success": True,
        "data": {
            "detections_timeline": list(reversed(detections_timeline)),
            "severity_distribution": severity_dist,
            "time_distribution": time_dist,
            "confidence_scores": [
                {"range": "70-80%", "count": random.randint(5, 15)},
                {"range": "80-90%", "count": random.randint(10, 25)},
                {"range": "90-95%", "count": random.randint(15, 30)},
                {"range": "95-100%", "count": random.randint(20, 40)}
            ]
        }
    })

# ==================== ALERT ENDPOINTS ====================

@app.route('/api/alerts/configure', methods=['POST'])
def configure_alerts():
    """Configure alert settings"""
    data = request.json
    
    # In production, save to database
    return jsonify({
        "success": True,
        "message": "Alert settings updated successfully",
        "settings": data
    })

@app.route('/api/alerts/send', methods=['POST'])
def send_alert():
    """Send emergency alert"""
    data = request.json
    message = data.get('message', 'Emergency alert triggered')
    
    # Emit to all connected websocket clients
    socketio.emit('emergency_alert', {
        'message': message,
        'timestamp': datetime.now().isoformat(),
        'severity': 'critical'
    })
    
    return jsonify({
        "success": True,
        "message": "Alert sent successfully"
    })

# ==================== SETTINGS ENDPOINTS ====================

@app.route('/api/settings', methods=['GET'])
def get_settings():
    """Get current system settings"""
    return jsonify({
        "success": True,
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
                "email_enabled": True,
                "sms_enabled": True,
                "push_enabled": True
            }
        }
    })

@app.route('/api/settings', methods=['POST'])
def update_settings():
    """Update system settings"""
    data = request.json
    
    return jsonify({
        "success": True,
        "message": "Settings updated successfully",
        "data": data
    })

# ==================== HELPER FUNCTIONS ====================

def save_detection(detection):
    """Save detection to database"""
    conn = sqlite3.connect('fire_detection.db')
    c = conn.cursor()
    
    c.execute('''INSERT INTO detections 
                 (timestamp, latitude, longitude, confidence, severity, status, image_url, temperature, wind_speed)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
              (detection['timestamp'],
               detection['location']['latitude'],
               detection['location']['longitude'],
               detection['confidence'],
               detection['severity'],
               'new',
               f'/images/detection_{int(time.time())}.jpg',
               detection['temperature'],
               detection['wind_speed']))
    
    conn.commit()
    conn.close()

# ==================== WEBSOCKET EVENTS ====================

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('connection_response', {'data': 'Connected to Fire Detection API'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('request_update')
def handle_update_request():
    """Client requests real-time update"""
    emit('drone_update', drone_state)

# ==================== BACKGROUND TASKS ====================

def simulate_drone_movement():
    """Simulate drone movement and battery drain"""
    while True:
        time.sleep(5)  # Update every 5 seconds
        
        # Update position (simulate patrol pattern)
        drone_state['latitude'] += random.uniform(-0.001, 0.001)
        drone_state['longitude'] += random.uniform(-0.001, 0.001)
        
        # Update battery
        if drone_state['status'] == 'active':
            drone_state['battery'] = max(0, drone_state['battery'] - 0.5)
            drone_state['flight_time'] += 0.083  # 5 seconds in minutes
        
        # Update altitude
        drone_state['altitude'] = random.randint(100, 150)
        
        # Broadcast to all connected clients
        socketio.emit('drone_update', drone_state)
        
        # Random fire detection broadcast
        if random.random() < 0.1:  # 10% chance every 5 seconds
            detection = {
                'latitude': drone_state['latitude'] + random.uniform(-0.005, 0.005),
                'longitude': drone_state['longitude'] + random.uniform(-0.005, 0.005),
                'severity': random.choice(['low', 'medium', 'high', 'critical']),
                'confidence': random.uniform(0.75, 0.99),
                'timestamp': datetime.now().isoformat()
            }
            socketio.emit('fire_detected', detection)

# Start background thread
thread = Thread(target=simulate_drone_movement)
thread.daemon = True
thread.start()

# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """API health check"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    })

@app.route('/', methods=['GET'])
def home():
    """API documentation"""
    return jsonify({
        "message": "AI Forest Fire Detection API",
        "version": "1.0.0",
        "endpoints": {
            "drone": [
                "GET /api/drone/status",
                "POST /api/drone/command"
            ],
            "detections": [
                "GET /api/detections/live",
                "GET /api/detections/history",
                "GET /api/detections/summary"
            ],
            "weather": [
                "GET /api/weather"
            ],
            "analytics": [
                "GET /api/analytics"
            ],
            "alerts": [
                "POST /api/alerts/configure",
                "POST /api/alerts/send"
            ],
            "settings": [
                "GET /api/settings",
                "POST /api/settings"
            ]
        }
    })

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
