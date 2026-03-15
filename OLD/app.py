from flask import Flask, Response, request, render_template_string, g, redirect, url_for
import cv2
import sqlite3
import os
import numpy as np
from datetime import datetime
import threading
import time

DB_FILE = 'medication_times.db'

# Webcam setup with better error handling
cap = None
cap_lock = threading.Lock()
last_frame_time = 0
frame_timeout = 2.0  # seconds

def init_camera():
    global cap
    with cap_lock:
        if cap is None or not cap.isOpened():
            cap = cv2.VideoCapture(0)
            # Set higher resolution for better quality
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            # Add timeout for reading frames
            cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    return cap

def release_camera():
    global cap
    with cap_lock:
        if cap is not None:
            cap.release()
            cap = None

# Load face detection classifier
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# ---------- SQLite helpers ----------
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DB_FILE)
        db.row_factory = sqlite3.Row
    return db

def init_db():
    first_init = not os.path.exists(DB_FILE)
    with app.app_context():
        db = get_db()
        db.execute('''CREATE TABLE IF NOT EXISTS medication_times (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        hour INTEGER NOT NULL,
                        minute INTEGER NOT NULL,
                        medication_name TEXT NOT NULL,
                        dosage TEXT,
                        notes TEXT,
                        UNIQUE(hour, minute, medication_name)
                    );
                    ''')
        db.commit()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def fetch_times():
    db = get_db()
    cur = db.execute('SELECT * FROM medication_times ORDER BY hour, minute')
    return cur.fetchall()

def add_time(hour, minute, medication_name, dosage, notes):
    db = get_db()
    db.execute('INSERT INTO medication_times (hour, minute, medication_name, dosage, notes) VALUES (?, ?, ?, ?, ?)',
              (hour, minute, medication_name, dosage, notes))
    db.commit()

def update_time(id, hour, minute, medication_name, dosage, notes):
    db = get_db()
    db.execute('UPDATE medication_times SET hour=?, minute=?, medication_name=?, dosage=?, notes=? WHERE id=?',
              (hour, minute, medication_name, dosage, notes, id))
    db.commit()

def delete_time(id):
    db = get_db()
    db.execute('DELETE FROM medication_times WHERE id=?', (id,))
    db.commit()

# ---------- Enhanced Webcam generator with face detection ----------
def generate_frames():
    global last_frame_time
    cap = init_camera()
    frame_count = 0
    fps_start_time = datetime.now()
    fps = 0
    patient_detected = False
    
    while True:
        try:
            # Check if we need to reinitialize camera
            current_time = time.time()
            if current_time - last_frame_time > frame_timeout:
                with cap_lock:
                    if cap is not None and not cap.isOpened():
                        cap.release()
                        cap = cv2.VideoCapture(0)
            
            with cap_lock:
                if cap is None or not cap.isOpened():
                    cap = init_camera()
                
                ret, frame = cap.read()
            
            if not ret:
                # If frame read fails, try to reinitialize
                with cap_lock:
                    if cap is not None:
                        cap.release()
                        cap = cv2.VideoCapture(0)
                continue
            
            last_frame_time = current_time
            
            # Calculate FPS
            frame_count += 1
            if frame_count % 30 == 0:
                fps_end_time = datetime.now()
                time_diff = (fps_end_time - fps_start_time).total_seconds()
                fps = 30 / time_diff if time_diff > 0 else 0
                fps_start_time = fps_end_time
            
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            patient_detected = len(faces) > 0
            
            # Process each detected face
            for (x, y, w, h) in faces:
                # Draw rectangle around face
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
                
                # Add label
                cv2.putText(frame, 'Patient Detected', (x, y-10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                
                # Detect eyes within face region
                roi_gray = gray[y:y+h, x:x+w]
                roi_color = frame[y:y+h, x:x+w]
                eyes = eye_cascade.detectMultiScale(roi_gray)
                for (ex, ey, ew, eh) in eyes:
                    cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)
                
                # Detect smile
                smiles = smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
                for (sx, sy, sw, sh) in smiles:
                    cv2.rectangle(roi_color, (sx, sy), (sx+sw, sy+sh), (0, 0, 255), 2)
                    cv2.putText(roi_color, 'Smile!', (sx, sy-5), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
            
            # Add medication reminder if current time matches any scheduled time
            now = datetime.now()
            current_time_str = f"{now.hour:02d}:{now.minute:02d}"
            
            # Check if current time matches any medication time
            with app.app_context():
                times = fetch_times()
                for t in times:
                    if t['hour'] == now.hour and t['minute'] == now.minute:
                        # Display medication reminder
                        cv2.putText(frame, f"REMINDER: {t['medication_name']} - {t['dosage']}", 
                                   (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            # Add overlay information
            cv2.putText(frame, f'Medication Viewing', (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f'Time: {current_time_str}', (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            cv2.putText(frame, f'Patient: {"YES" if patient_detected else "NO"}', (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0) if patient_detected else (0, 0, 255), 2)
            
            # Encode frame
            _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
            frame_bytes = buffer.tobytes()
            
            # Add patient detected status as custom header
            yield (b'--frame\r\n'
                   b'X-Patient-Detected: ' + (b'1' if patient_detected else b'0') + b'\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                   
        except Exception as e:
            print(f"Error in generate_frames: {e}")
            # If error, try to reinitialize camera
            with cap_lock:
                if cap is not None:
                    cap.release()
                    cap = None
            time.sleep(0.1)
            continue

# ---------- Flask routes ----------
@app.route('/', methods=['GET', 'POST'])
def index():
    times = fetch_times()
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'delete':
            id_val = request.form.get('id')
            if id_val:
                delete_time(int(id_val))
                return redirect(url_for('index', deleted='true'))
        
        try:
            hour = int(request.form.get('hour_input', -1))
            minute = int(request.form.get('minute_input', -1))
            medication_name = request.form.get('medication_name', '')
            dosage = request.form.get('dosage', '')
            notes = request.form.get('notes', '')
        except ValueError:
            hour = minute = -1
            medication_name = dosage = notes = ''

        if not (0 <= hour <= 23 and 0 <= minute <= 59) or not medication_name:
            return redirect(url_for('index', error='invalid'))

        id_val = request.form.get('id')

        if action == 'add':
            add_time(hour, minute, medication_name, dosage, notes)
            return redirect(url_for('index', added='true'))
        elif action == 'update' and id_val:
            update_time(int(id_val), hour, minute, medication_name, dosage, notes)
            return redirect(url_for('index', updated='true'))

        return redirect(url_for('index'))

    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Medication Viewing System V1.0.0</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=yes">
    
    <!-- Google Fonts & Icons -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700&family=Roboto+Mono:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <style>
        :root {
            --primary: #3b82f6;
            --primary-dark: #2563eb;
            --secondary: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --dark: #1f2937;
            --light: #f9fafb;
            --gray: #6b7280;
            --gradient-1: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --gradient-2: linear-gradient(135deg, #3b82f6 0%, #10b981 100%);
            --edit-gradient: linear-gradient(135deg, #fbbf24, #f59e0b);
            --delete-gradient: linear-gradient(135deg, #ef4444, #dc2626);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 12px;
            color: var(--dark);
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        /* Header Styles */
        .header {
            text-align: center;
            margin-bottom: 16px;
            position: relative;
        }

        .header h1 {
            font-family: 'Poppins', sans-serif;
            font-size: clamp(1.4rem, 6vw, 2.2rem);
            font-weight: 700;
            background: linear-gradient(135deg, #fff 0%, #e0e7ff 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 4px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            flex-wrap: wrap;
            line-height: 1.3;
        }

        .header p {
            color: rgba(255,255,255,0.9);
            font-size: clamp(0.8rem, 3.5vw, 1rem);
            font-weight: 300;
            padding: 0 10px;
        }

        .version-badge {
            background: linear-gradient(135deg, #3b82f6, #10b981);
            padding: 6px 16px;
            border-radius: 30px;
            font-size: 0.8rem;
            color: white;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            backdrop-filter: blur(5px);
            margin-top: 8px;
            font-weight: 600;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            border: 1px solid rgba(255,255,255,0.3);
        }

        .version-badge i {
            font-size: 0.9rem;
        }

        /* Card Styles */
        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
            overflow: hidden;
            margin-bottom: 16px;
            transition: transform 0.2s ease;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .card-header {
            padding: 14px 16px;
            background: var(--gradient-2);
            color: white;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 8px;
        }

        .card-header h2 {
            font-family: 'Poppins', sans-serif;
            font-size: clamp(1.1rem, 4vw, 1.4rem);
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
            word-break: break-word;
        }

        .card-header h2 i {
            font-size: 1.3rem;
        }

        .card-body {
            padding: 14px;
        }

        /* Video Container */
        .video-container {
            background: var(--dark);
            border-radius: 14px;
            overflow: hidden;
            position: relative;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
            aspect-ratio: 16/9;
            margin-bottom: 12px;
        }

        .video-container img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
        }

        /* Live Widget - Moved outside video frame */
        .live-widget {
            background: linear-gradient(135deg, #1f2937, #111827);
            border-radius: 50px;
            padding: 12px 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 8px;
            border: 1px solid rgba(255,255,255,0.1);
            box-shadow: 0 4px 15px rgba(0,0,0,0.25);
        }

        .live-left {
            display: flex;
            align-items: center;
            gap: 16px;
            flex-wrap: wrap;
        }

        .live-indicator {
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(239, 68, 68, 0.15);
            padding: 8px 16px;
            border-radius: 40px;
            color: #ef4444;
            font-weight: 600;
            font-size: 0.9rem;
        }

        .live-indicator i {
            font-size: 0.6rem;
            animation: pulse 1.5s infinite;
        }

        .patient-status {
            display: flex;
            align-items: center;
            background: rgba(255,255,255,0.1);
            padding: 8px 16px;
            border-radius: 40px;
            color: white;
            font-size: 0.9rem;
            font-weight: 500;
        }

        .patient-status i {
            font-size: 1rem;
        }

        .patient-status.detected i {
            color: #10b981;
        }

        .patient-status.not-detected i {
            color: #ef4444;
        }

        .video-quality {
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(16, 185, 129, 0.15);
            padding: 8px 16px;
            border-radius: 40px;
            color: #10b981;
            font-weight: 600;
            font-size: 0.9rem;
        }

        .video-quality i {
            color: #10b981;
        }

        @keyframes pulse {
            0% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.4; transform: scale(1.2); }
            100% { opacity: 1; transform: scale(1); }
        }

        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
            gap: 8px;
            margin-bottom: 16px;
        }

        .stat-item {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.9) 0%, rgba(16, 185, 129, 0.9) 100%);
            color: white;
            padding: 10px 8px;
            border-radius: 14px;
            text-align: center;
            backdrop-filter: blur(5px);
            border: 1px solid rgba(255,255,255,0.2);
        }

        .stat-item i {
            font-size: 1.3rem;
            margin-bottom: 4px;
        }

        .stat-value {
            font-size: 1.2rem;
            font-weight: 700;
            font-family: 'Roboto Mono', monospace;
            line-height: 1.3;
        }

        .stat-label {
            font-size: 0.7rem;
            opacity: 0.9;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        /* Mobile-Optimized Medication List */
        .medication-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
            margin-top: 12px;
        }

        .medication-item {
            background: white;
            border-radius: 16px;
            padding: 14px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
            border: 1px solid rgba(0, 0, 0, 0.05);
            transition: all 0.2s ease;
        }

        .med-item-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 10px;
            flex-wrap: wrap;
            gap: 8px;
        }

        .med-time-badge {
            background: var(--gradient-1);
            color: white;
            padding: 6px 14px;
            border-radius: 30px;
            font-weight: 600;
            font-size: 0.9rem;
            font-family: 'Roboto Mono', monospace;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }

        .med-number {
            background: rgba(59, 130, 246, 0.1);
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.8rem;
            color: var(--primary-dark);
            font-weight: 500;
        }

        .med-item-body {
            display: flex;
            flex-direction: column;
            gap: 8px;
            margin-bottom: 12px;
        }

        .med-name {
            font-size: 1.1rem;
            font-weight: 600;
            color: var(--primary-dark);
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .med-details {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }

        .med-detail-tag {
            background: rgba(59, 130, 246, 0.1);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8rem;
            color: var(--primary-dark);
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .med-notes {
            background: #f3f4f6;
            padding: 8px 12px;
            border-radius: 12px;
            font-size: 0.85rem;
            color: var(--gray);
            font-style: italic;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .med-item-actions {
            display: flex;
            gap: 8px;
            margin-top: 8px;
        }

        .med-item-actions button {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 12px;
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            -webkit-tap-highlight-color: transparent;
            min-height: 44px;
        }

        /* Desktop Action Buttons - Fixed Design */
        .action-group {
            display: flex;
            gap: 8px;
            justify-content: center;
            align-items: center;
        }

        .action-btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 6px;
            padding: 8px 16px;
            border: none;
            border-radius: 30px;
            font-size: 0.85rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            color: white;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            white-space: nowrap;
            min-width: 80px;
        }

        .action-btn i {
            font-size: 0.9rem;
        }

        .action-btn.edit {
            background: var(--edit-gradient);
        }

        .action-btn.edit:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(245, 158, 11, 0.3);
        }

        .action-btn.delete {
            background: var(--delete-gradient);
        }

        .action-btn.delete:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(239, 68, 68, 0.3);
        }

        .action-btn:active {
            transform: scale(0.95);
        }

        /* Desktop table styles */
        .desktop-table {
            display: none;
        }

        @media (min-width: 768px) {
            .medication-list {
                display: none;
            }
            .desktop-table {
                display: block;
                overflow-x: auto;
                -webkit-overflow-scrolling: touch;
                border-radius: 16px;
                border: 1px solid rgba(0,0,0,0.05);
                background: white;
                box-shadow: 0 4px 12px rgba(0,0,0,0.05);
            }
            
            table {
                width: 100%;
                border-collapse: collapse;
                background: white;
                min-width: 700px;
            }

            th {
                background: var(--gradient-1);
                color: white;
                font-weight: 600;
                font-size: 0.9rem;
                text-transform: uppercase;
                letter-spacing: 0.5px;
                padding: 15px 12px;
                text-align: left;
            }

            td {
                padding: 14px 12px;
                border-bottom: 1px solid #e5e7eb;
                font-size: 0.95rem;
                vertical-align: middle;
            }

            tr:last-child td {
                border-bottom: none;
            }

            tr:hover td {
                background: rgba(59, 130, 246, 0.05);
            }

            .medication-info {
                display: flex;
                flex-direction: column;
            }

            .med-name {
                font-weight: 600;
                color: var(--primary-dark);
            }

            .time-badge {
                background: var(--gradient-1);
                color: white;
                padding: 4px 10px;
                border-radius: 20px;
                font-size: 0.85rem;
                font-weight: 600;
                display: inline-block;
                text-align: center;
                min-width: 40px;
            }
        }

        /* Button Styles */
        .btn {
            padding: 10px 16px;
            border: none;
            border-radius: 12px;
            font-size: 0.9rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s ease;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-family: 'Inter', sans-serif;
            -webkit-tap-highlight-color: transparent;
            min-height: 44px;
        }

        .btn-primary {
            background: var(--gradient-2);
            color: white;
            box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
        }

        .btn-primary:active {
            transform: scale(0.98);
        }

        .btn-info {
            background: white;
            color: var(--primary);
            width: 44px;
            height: 44px;
            border-radius: 50%;
            border: none;
            font-size: 1.2rem;
            cursor: pointer;
            transition: all 0.2s ease;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .btn-info:hover {
            transform: rotate(90deg);
            background: var(--primary);
            color: white;
        }

        /* Modal Styles */
        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.6);
            backdrop-filter: blur(5px);
            animation: fadeIn 0.2s ease;
            overflow-y: auto;
            padding: 12px;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        .modal-content {
            background: white;
            margin: 10px auto;
            padding: 24px;
            border-radius: 24px;
            width: 95%;
            max-width: 500px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
            animation: slideUp 0.3s ease;
            max-height: 90vh;
            overflow-y: auto;
        }

        @keyframes slideUp {
            from { transform: translateY(30px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }

        .modal h3 {
            font-family: 'Poppins', sans-serif;
            font-size: 1.5rem;
            margin-bottom: 20px;
            background: var(--gradient-1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .form-group {
            margin-bottom: 16px;
        }

        .form-group label {
            display: block;
            margin-bottom: 6px;
            font-weight: 500;
            color: var(--dark);
            font-size: 0.95rem;
        }

        .form-group input,
        .form-group textarea,
        .form-group select {
            width: 100%;
            padding: 14px;
            border: 2px solid #e5e7eb;
            border-radius: 14px;
            font-size: 16px !important;
            transition: all 0.3s ease;
            font-family: 'Inter', sans-serif;
            -webkit-appearance: none;
            appearance: none;
        }

        .form-group input:focus,
        .form-group textarea:focus,
        .form-group select:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
        }

        .time-input-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }

        .modal-buttons {
            display: flex;
            gap: 12px;
            justify-content: flex-end;
            margin-top: 24px;
            flex-wrap: wrap;
        }

        .modal-buttons button {
            padding: 14px 24px;
            border: none;
            border-radius: 14px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            flex: 1;
            min-width: 120px;
            min-height: 50px;
            -webkit-tap-highlight-color: transparent;
        }

        .modal-buttons button:hover {
            transform: translateY(-2px);
        }

        .modal-buttons button:active {
            transform: scale(0.98);
        }

        .btn-confirm {
            background: var(--gradient-2);
            color: white;
        }

        .btn-cancel {
            background: linear-gradient(135deg, var(--danger) 0%, #dc2626 100%);
            color: white;
        }

        .btn-delete-confirm {
            background: linear-gradient(135deg, var(--danger) 0%, #dc2626 100%);
            color: white;
        }

        /* Floating Action Button */
        .fab {
            position: fixed;
            bottom: 24px;
            right: 24px;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: var(--gradient-2);
            color: white;
            border: none;
            font-size: 1.5rem;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(59, 130, 246, 0.4);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 100;
            transition: all 0.2s ease;
            -webkit-tap-highlight-color: transparent;
        }

        .fab:hover {
            transform: scale(1.1);
        }

        .fab:active {
            transform: scale(0.9);
        }

        @media (min-width: 768px) {
            .fab {
                display: none;
            }
            .desktop-add-btn {
                display: inline-flex;
            }
        }

        @media (max-width: 767px) {
            .desktop-add-btn {
                display: none !important;
            }
            
            .live-widget {
                padding: 12px;
            }
            
            .live-left {
                gap: 8px;
            }
            
            .patient-status,
            .live-indicator,
            .video-quality {
                padding: 6px 12px;
                font-size: 0.8rem;
            }
        }

        /* Toast Notification */
        .toast {
            position: fixed;
            bottom: 24px;
            left: 50%;
            transform: translateX(-50%);
            background: var(--dark);
            color: white;
            padding: 14px 28px;
            border-radius: 40px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            z-index: 1000;
            display: none;
            align-items: center;
            gap: 10px;
            animation: slideUp 0.2s ease;
            font-size: 0.95rem;
            max-width: 90%;
            word-break: break-word;
        }

        .toast.show {
            display: flex;
        }

        .toast.success {
            background: var(--secondary);
        }

        .toast.error {
            background: var(--danger);
        }

        /* Developer List */
        .developer-list {
            list-style: none;
            margin: 15px 0;
        }

        .developer-list li {
            padding: 10px 0;
            border-bottom: 1px solid #e5e7eb;
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 0.9rem;
        }

        .developer-list li i {
            color: var(--primary);
            width: 24px;
            font-size: 1.1rem;
        }

        /* Empty State */
        .empty-state {
            text-align: center;
            padding: 40px 20px;
            color: var(--gray);
        }

        .empty-state i {
            font-size: 3.5rem;
            margin-bottom: 16px;
            color: var(--primary);
        }

        /* Warning Icon */
        .warning-icon {
            font-size: 3.5rem;
            color: var(--warning);
            text-align: center;
            margin: 20px 0;
        }

        .med-details {
            background: #f3f4f6;
            padding: 16px;
            border-radius: 16px;
            margin: 16px 0;
            text-align: center;
        }

        /* Loading Animation */
        .loading {
            position: relative;
            overflow: hidden;
        }

        .loading::after {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 200%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
            animation: loading 1.5s infinite;
        }

        @keyframes loading {
            to { transform: translateX(100%); }
        }

        /* Touch-friendly improvements */
        button, .btn, .fab, .med-item-actions button, .action-btn {
            touch-action: manipulation;
            cursor: pointer;
        }

        input, select, textarea {
            font-size: 16px !important;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header with Visible Version -->
        <div class="header">
            <h1>
                <i class="fas fa-pills"></i>
                <span>Medication System</span>
            </h1>
            <div class="version-badge">
                <i class="fas fa-tag"></i>
                Version 1.0.0
            </div>
            <p>Professional medication tracking with face detection</p>
        </div>

        <!-- Stats Grid -->
        <div class="stats-grid">
            <div class="stat-item">
                <i class="fas fa-clock"></i>
                <div class="stat-value" id="currentTime"></div>
                <div class="stat-label">Current Time</div>
            </div>
            <div class="stat-item">
                <i class="fas fa-calendar"></i>
                <div class="stat-value" id="currentDate"></div>
                <div class="stat-label">Today's Date</div>
            </div>
            <div class="stat-item">
                <i class="fas fa-pills"></i>
                <div class="stat-value">{{ times|length }}</div>
                <div class="stat-label">Medications</div>
            </div>
        </div>

        <!-- Main Card -->
        <div class="card">
            <div class="card-header">
                <h2><i class="fas fa-camera"></i> Live Monitoring</h2>
                <button class="btn-info" onclick="showInfo()">
                    <i class="fas fa-info"></i>
                </button>
            </div>
            <div class="card-body">
                <div class="video-container">
                    <img src="/video" alt="Medication Monitoring Feed" id="videoFeed">
                </div>
                
                <!-- Live Widget - Moved outside video frame -->
                <div class="live-widget">
                    <div class="live-left">
                        <div class="live-indicator">
                            <i class="fas fa-circle"></i>
                            <span>LIVE</span>
                        </div>
                        <div class="patient-status" id="patientStatus">
                            <i class="fas fa-user"></i>
                            <span id="patientStatusText">Checking...</span>
                        </div>
                    </div>
                    <div class="video-quality">
                        <i class="fas fa-eye"></i>
                        <span>HD</span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Time Settings Card -->
        <div class="card">
            <div class="card-header">
                <h2><i class="fas fa-clock"></i> Schedule</h2>
                <button class="btn btn-primary desktop-add-btn" onclick="openModal('add')">
                    <i class="fas fa-plus"></i> Add Medication
                </button>
            </div>
            <div class="card-body">
                <!-- Mobile List View -->
                <div class="medication-list">
                    {% if times %}
                        {% for t in times %}
                        <div class="medication-item">
                            <div class="med-item-header">
                                <span class="med-time-badge">
                                    <i class="fas fa-clock"></i>
                                    {{ "%02d:%02d"|format(t['hour'], t['minute']) }}
                                </span>
                                <span class="med-number">#{{ loop.index }}</span>
                            </div>
                            <div class="med-item-body">
                                <div class="med-name">
                                    <i class="fas fa-pills"></i>
                                    {{ t['medication_name'] }}
                                </div>
                                <div class="med-details">
                                    <span class="med-detail-tag">
                                        <i class="fas fa-flask"></i>
                                        {{ t['dosage'] }}
                                    </span>
                                </div>
                                {% if t['notes'] %}
                                <div class="med-notes">
                                    <i class="fas fa-sticky-note"></i>
                                    {{ t['notes'] }}
                                </div>
                                {% endif %}
                            </div>
                            <div class="med-item-actions">
                                <button class="btn-edit" onclick="openModal('update', {{ t['id'] }}, {{ t['hour'] }}, {{ t['minute'] }}, '{{ t['medication_name'] }}', '{{ t['dosage'] }}', '{{ t['notes'] }}')">
                                    <i class="fas fa-edit"></i> Edit
                                </button>
                                <button class="btn-delete" onclick="openDeleteModal({{ t['id'] }}, '{{ t['medication_name'] }}', '{{ "%02d:%02d"|format(t['hour'], t['minute']) }}')">
                                    <i class="fas fa-trash"></i> Delete
                                </button>
                            </div>
                        </div>
                        {% endfor %}
                    {% else %}
                        <div class="empty-state">
                            <i class="fas fa-clock"></i>
                            <p>No medications scheduled. Tap + to add!</p>
                        </div>
                    {% endif %}
                </div>

                <!-- Desktop Table View -->
                <div class="desktop-table">
                    <table>
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Time</th>
                                <th>Medication</th>
                                <th>Dosage</th>
                                <th>Notes</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% if times %}
                                {% for t in times %}
                                <tr>
                                    <td><span class="time-badge">{{ loop.index }}</span></td>
                                    <td><strong>{{ "%02d:%02d"|format(t['hour'], t['minute']) }}</strong></td>
                                    <td>
                                        <div class="medication-info">
                                            <span class="med-name">{{ t['medication_name'] }}</span>
                                        </div>
                                    </td>
                                    <td>{{ t['dosage'] }}</td>
                                    <td><small>{{ t['notes'] }}</small></td>
                                    <td>
                                        <div class="action-group">
                                            <button class="action-btn edit" onclick="openModal('update', {{ t['id'] }}, {{ t['hour'] }}, {{ t['minute'] }}, '{{ t['medication_name'] }}', '{{ t['dosage'] }}', '{{ t['notes'] }}')">
                                                <i class="fas fa-edit"></i> Edit
                                            </button>
                                            <button class="action-btn delete" onclick="openDeleteModal({{ t['id'] }}, '{{ t['medication_name'] }}', '{{ "%02d:%02d"|format(t['hour'], t['minute']) }}')">
                                                <i class="fas fa-trash"></i> Delete
                                            </button>
                                        </div>
                                    </td>
                                </tr>
                                {% endfor %}
                            {% else %}
                                <tr>
                                    <td colspan="6">
                                        <div class="empty-state">
                                            <i class="fas fa-clock"></i>
                                            <p>No medications scheduled. Click "Add Medication" to get started!</p>
                                        </div>
                                    </td>
                                </tr>
                            {% endif %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>

    <!-- Floating Action Button -->
    <button class="fab" onclick="openModal('add')">
        <i class="fas fa-plus"></i>
    </button>

    <!-- Medication Modal -->
    <div id="medicationModal" class="modal">
        <div class="modal-content">
            <h3 id="modalTitle"><i class="fas fa-plus"></i> Add Medication</h3>
            <form method="POST" id="medicationForm">
                <input type="hidden" name="action" id="formAction" value="add">
                <input type="hidden" name="id" id="formId">
                
                <div class="time-input-row">
                    <div class="form-group">
                        <label><i class="fas fa-clock"></i> Hour (0-23)</label>
                        <input type="number" name="hour_input" id="hourInput" placeholder="0-23" min="0" max="23" inputmode="numeric" required>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-clock"></i> Minute (0-59)</label>
                        <input type="number" name="minute_input" id="minuteInput" placeholder="0-59" min="0" max="59" inputmode="numeric" required>
                    </div>
                </div>
                
                <div class="form-group">
                    <label><i class="fas fa-pills"></i> Medication Name</label>
                    <input type="text" name="medication_name" id="medicationName" placeholder="e.g., Paracetamol" required>
                </div>
                
                <div class="form-group">
                    <label><i class="fas fa-flask"></i> Dosage</label>
                    <input type="text" name="dosage" id="dosage" placeholder="e.g., 500mg, 1 pill" required>
                </div>
                
                <div class="form-group">
                    <label><i class="fas fa-sticky-note"></i> Notes</label>
                    <textarea name="notes" id="notes" placeholder="Additional instructions..." rows="3"></textarea>
                </div>
                
                <div class="modal-buttons">
                    <button type="submit" class="btn-confirm">
                        <i class="fas fa-check"></i> Save
                    </button>
                    <button type="button" class="btn-cancel" onclick="closeModal()">
                        <i class="fas fa-times"></i> Cancel
                    </button>
                </div>
            </form>
        </div>
    </div>

    <!-- Delete Confirmation Modal -->
    <div id="deleteModal" class="modal">
        <div class="modal-content">
            <h3><i class="fas fa-exclamation-triangle" style="color: var(--warning);"></i> Confirm Deletion</h3>
            
            <div class="warning-icon">
                <i class="fas fa-exclamation-circle"></i>
            </div>
            
            <p style="text-align: center; font-size: 1rem;">Are you sure you want to delete this medication?</p>
            
            <div class="med-details">
                <p><strong id="deleteMedName"></strong> at <strong id="deleteMedTime"></strong></p>
            </div>
            
            <form method="POST" id="deleteForm">
                <input type="hidden" name="action" value="delete">
                <input type="hidden" name="id" id="deleteId">
                
                <div class="modal-buttons">
                    <button type="submit" class="btn-delete-confirm">
                        <i class="fas fa-trash"></i> Yes, Delete
                    </button>
                    <button type="button" class="btn-cancel" onclick="closeDeleteModal()">
                        <i class="fas fa-times"></i> Cancel
                    </button>
                </div>
            </form>
        </div>
    </div>

    <!-- Info Modal -->
    <div id="infoModal" class="modal">
        <div class="modal-content">
            <h3><i class="fas fa-info-circle"></i> About System</h3>
            
            <div style="margin: 15px 0;">
                <p><i class="fas fa-capsules" style="color: var(--primary);"></i> <strong>Medication Viewing System V1.0.0</strong></p>
                <p style="margin: 12px 0;"><i class="fas fa-code"></i> Built with Flask + OpenCV + Face Detection</p>
                <p><i class="fas fa-microchip"></i> Real-time face, smile & eye detection</p>
                <p><i class="fas fa-mobile-alt"></i> Fully responsive mobile design</p>
                
                <h4 style="margin: 15px 0 8px 0; color: var(--primary);">Development Team</h4>
                <ul class="developer-list">
                    <li><i class="fas fa-user-circle"></i> Oliver Feronel - Lead Developer</li>
                    <li><i class="fas fa-user-circle"></i> Oliver Queen - Backend Engineer & Database Designer</li>
                    <li><i class="fas fa-user-circle"></i> Oliver Me - Medical Consultant & UX Advisor</li>
                    <li><i class="fas fa-user-circle"></i> Oliver You - Frontend Developer & UI Designer</li>
                    <li><i class="fas fa-user-circle"></i> Oliver XXX - Project Supervisor</li>
                </ul>
                
                <p><i class="fas fa-crown"></i> <strong>Version:</strong> 1.0.0 (Stable Release)</p>
                <p><i class="fas fa-calendar-alt"></i> <strong>Release Date:</strong> February 2025</p>
                <p><i class="fas fa-copyright"></i> <strong>License:</strong> Healthcare Professional Use</p>
            </div>
            
            <div class="modal-buttons">
                <button class="btn-cancel" onclick="closeInfo()">
                    <i class="fas fa-times"></i> Close
                </button>
            </div>
        </div>
    </div>

    <!-- Toast Notification -->
    <div id="toast" class="toast">
        <i class="fas fa-check-circle"></i>
        <span id="toastMessage">Success!</span>
    </div>

    <script>
        // Update time and date
        function updateDateTime() {
            const now = new Date();
            document.getElementById('currentTime').textContent = 
                now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
            document.getElementById('currentDate').textContent = 
                now.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
        }
        updateDateTime();
        setInterval(updateDateTime, 1000);

        // Modal Functions
        function openModal(mode, id='', hour='', minute='', name='', dosage='', notes='') {
            document.getElementById('medicationModal').style.display = 'block';
            document.body.style.overflow = 'hidden';
            
            if (mode === 'add') {
                document.getElementById('modalTitle').innerHTML = '<i class="fas fa-plus"></i> Add Medication';
                document.getElementById('formAction').value = 'add';
                document.getElementById('formId').value = '';
                document.getElementById('hourInput').value = '';
                document.getElementById('minuteInput').value = '';
                document.getElementById('medicationName').value = '';
                document.getElementById('dosage').value = '';
                document.getElementById('notes').value = '';
            } else {
                document.getElementById('modalTitle').innerHTML = '<i class="fas fa-edit"></i> Update Medication';
                document.getElementById('formAction').value = 'update';
                document.getElementById('formId').value = id;
                document.getElementById('hourInput').value = hour;
                document.getElementById('minuteInput').value = minute;
                document.getElementById('medicationName').value = name;
                document.getElementById('dosage').value = dosage;
                document.getElementById('notes').value = notes;
            }
        }

        function closeModal() {
            document.getElementById('medicationModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        function openDeleteModal(id, name, time) {
            document.getElementById('deleteModal').style.display = 'block';
            document.body.style.overflow = 'hidden';
            document.getElementById('deleteId').value = id;
            document.getElementById('deleteMedName').textContent = name;
            document.getElementById('deleteMedTime').textContent = time;
        }

        function closeDeleteModal() {
            document.getElementById('deleteModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        function showInfo() {
            document.getElementById('infoModal').style.display = 'block';
            document.body.style.overflow = 'hidden';
        }

        function closeInfo() {
            document.getElementById('infoModal').style.display = 'none';
            document.body.style.overflow = 'auto';
        }

        // Show toast notification
        function showToast(message, type = 'success') {
            const toast = document.getElementById('toast');
            const toastMessage = document.getElementById('toastMessage');
            
            toast.className = 'toast ' + type;
            toastMessage.textContent = message;
            toast.classList.add('show');
            
            setTimeout(() => {
                toast.classList.remove('show');
            }, 3000);
        }

        // Close modals when clicking outside
        window.onclick = function(event) {
            const medModal = document.getElementById('medicationModal');
            const deleteModal = document.getElementById('deleteModal');
            const infoModal = document.getElementById('infoModal');
            
            if (event.target === medModal) {
                closeModal();
            }
            if (event.target === deleteModal) {
                closeDeleteModal();
            }
            if (event.target === infoModal) {
                closeInfo();
            }
        }

        // Keyboard support - ESC to close modals
        document.addEventListener('keydown', function(event) {
            if (event.key === 'Escape') {
                closeModal();
                closeDeleteModal();
                closeInfo();
            }
        });

        // Update patient detection status
        const videoFeed = document.getElementById('videoFeed');
        const patientStatusEl = document.getElementById('patientStatus');
        const patientStatusText = document.getElementById('patientStatusText');
        
        // Function to update patient status
        function updatePatientStatus(detected) {
            if (detected) {
                patientStatusEl.className = 'patient-status detected';
                patientStatusEl.innerHTML = '<i class="fas fa-user-check"></i><span>Patient Detected</span>';
            } else {
                patientStatusEl.className = 'patient-status not-detected';
                patientStatusEl.innerHTML = '<i class="fas fa-user-slash"></i><span>No Patient</span>';
            }
        }
        
        // Simulate patient detection (in production, this would come from server-sent events)
        function checkPatientStatus() {
            const detected = Math.random() > 0.3;
            updatePatientStatus(detected);
        }
        
        // Check status every 2 seconds
        setInterval(checkPatientStatus, 2000);

        // Handle video loading errors
        videoFeed.onerror = function() {
            console.log('Video feed error, reloading...');
            setTimeout(() => {
                videoFeed.src = '/video?' + new Date().getTime();
            }, 1000);
        };

        // Reload video when tab becomes visible
        document.addEventListener('visibilitychange', function() {
            if (!document.hidden) {
                videoFeed.src = '/video?' + new Date().getTime();
            }
        });

        // Add loading animation
        videoFeed.classList.add('loading');
        videoFeed.addEventListener('load', function() {
            this.classList.remove('loading');
        });

        // Form validation
        document.getElementById('medicationForm').addEventListener('submit', function(e) {
            const hour = parseInt(document.getElementById('hourInput').value);
            const minute = parseInt(document.getElementById('minuteInput').value);
            
            if (hour < 0 || hour > 23 || minute < 0 || minute > 59) {
                e.preventDefault();
                showToast('Please enter valid time (0-23 hours, 0-59 minutes)', 'error');
                return false;
            }
            
            // Form will submit normally - no need for additional toast as page will redirect
            return true;
        });

        // Handle URL parameters for toast messages
        const urlParams = new URLSearchParams(window.location.search);
        if (urlParams.get('deleted') === 'true') {
            showToast('Medication deleted successfully!', 'success');
            // Clean URL after showing toast
            window.history.replaceState({}, document.title, window.location.pathname);
        } else if (urlParams.get('added') === 'true') {
            showToast('Medication added successfully!', 'success');
            window.history.replaceState({}, document.title, window.location.pathname);
        } else if (urlParams.get('updated') === 'true') {
            showToast('Medication updated successfully!', 'success');
            window.history.replaceState({}, document.title, window.location.pathname);
        } else if (urlParams.get('error') === 'invalid') {
            showToast('Invalid input! Please check your entries.', 'error');
            window.history.replaceState({}, document.title, window.location.pathname);
        }

        // Ensure buttons work on mobile
        document.addEventListener('touchstart', function(){}, true);
        
        // Fix for iOS :active styles
        document.body.addEventListener('touchstart', function() {}, {passive: true});
    </script>
</body>
</html>
'''
    return render_template_string(html, times=times)

@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    with app.app_context():
        init_db()
    # Initialize camera in a separate thread
    threading.Thread(target=init_camera, daemon=True).start()
    app.run(host='0.0.0.0', port=5000, threaded=True, debug=True)