import sqlite3
from datetime import datetime, timedelta
import random

def seed_database():
    """Populate database with sample fire detection data"""
    conn = sqlite3.connect('fire_detection.db')
    c = conn.cursor()
    
    # Sample data for detections
    severities = ['low', 'medium', 'high', 'critical']
    statuses = ['new', 'verified', 'false_alarm', 'under_investigation']
    
    # Base coordinates (Bhopal area)
    base_lat = 23.2599
    base_lon = 77.4126
    
    print("Seeding database with sample data...")
    
    # Create 50 sample detections over the past 7 days
    for i in range(50):
        days_ago = random.randint(0, 7)
        hours_ago = random.randint(0, 23)
        timestamp = (datetime.now() - timedelta(days=days_ago, hours=hours_ago)).isoformat()
        
        latitude = base_lat + random.uniform(-0.1, 0.1)
        longitude = base_lon + random.uniform(-0.1, 0.1)
        confidence = random.uniform(0.75, 0.99)
        severity = random.choice(severities)
        status = random.choice(statuses)
        temperature = random.uniform(30, 85)
        wind_speed = random.uniform(5, 25)
        
        c.execute('''INSERT INTO detections 
                     (timestamp, latitude, longitude, confidence, severity, status, image_url, temperature, wind_speed)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                  (timestamp, latitude, longitude, confidence, severity, status,
                   f'/images/detection_{i}.jpg', temperature, wind_speed))
    
    # Create some drone logs
    for i in range(100):
        hours_ago = random.randint(0, 24)
        timestamp = (datetime.now() - timedelta(hours=hours_ago)).isoformat()
        
        latitude = base_lat + random.uniform(-0.05, 0.05)
        longitude = base_lon + random.uniform(-0.05, 0.05)
        altitude = random.uniform(100, 200)
        battery = random.uniform(20, 100)
        status = random.choice(['active', 'hovering', 'returning', 'charging'])
        
        c.execute('''INSERT INTO drone_logs 
                     (timestamp, latitude, longitude, altitude, battery, status)
                     VALUES (?, ?, ?, ?, ?, ?)''',
                  (timestamp, latitude, longitude, altitude, battery, status))
    
    conn.commit()
    conn.close()
    
    print(f"✅ Successfully seeded database with 50 detections and 100 drone logs")

if __name__ == '__main__':
    seed_database()
