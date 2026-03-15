#!/usr/bin/env python3
"""
Standalone Sample Data Generator
Creates 10 medication times and 50 logs
"""

import sqlite3
import random
from datetime import datetime, timedelta

DB_FILE = 'medication_record_logs.db'

# Sample data
MEDICATIONS = [
    {"name": "Paracetamol", "dosage": "500mg", "person": "John Doe", "notes": "After meals"},
    {"name": "Amoxicillin", "dosage": "250mg", "person": "Jane Smith", "notes": "Every 8 hours"},
    {"name": "Ibuprofen", "dosage": "400mg", "person": "Mike Johnson", "notes": "With food"},
    {"name": "Metformin", "dosage": "850mg", "person": "Sarah Wilson", "notes": "Before breakfast"},
    {"name": "Lisinopril", "dosage": "10mg", "person": "Robert Brown", "notes": "Morning dose"},
    {"name": "Omeprazole", "dosage": "20mg", "person": "Emily Davis", "notes": "Before meals"},
    {"name": "Amlodipine", "dosage": "5mg", "person": "David Miller", "notes": "Daily"},
    {"name": "Levothyroxine", "dosage": "75mcg", "person": "Lisa Anderson", "notes": "Empty stomach"},
    {"name": "Metoprolol", "dosage": "50mg", "person": "James Taylor", "notes": "Twice daily"},
    {"name": "Gabapentin", "dosage": "300mg", "person": "Patricia White", "notes": "Bedtime"}
]

TIMES = [
    (8, 0),    # 8:00 AM
    (12, 0),   # 12:00 PM
    (14, 30),  # 2:30 PM
    (18, 0),   # 6:00 PM
    (22, 0),   # 10:00 PM
]

def init_db():
    """Initialize database tables"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Create medication_times table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medication_times (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hour INTEGER NOT NULL,
            minute INTEGER NOT NULL,
            medication_name TEXT NOT NULL,
            dosage TEXT,
            person_name TEXT DEFAULT 'Unknown',
            notes TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create medication_logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medication_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            medication_id INTEGER,
            medication_name TEXT NOT NULL,
            person_name TEXT DEFAULT 'Unknown',
            hour INTEGER NOT NULL,
            minute INTEGER NOT NULL,
            sent_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            dosage TEXT,
            notes TEXT,
            medecine_count INTEGER DEFAULT 1,
            status TEXT DEFAULT 'sent',
            sent_by TEXT DEFAULT 'system',
            FOREIGN KEY (medication_id) REFERENCES medication_times(id) ON DELETE SET NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized")

def clear_data():
    """Clear existing data"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM medication_logs")
    cursor.execute("DELETE FROM medication_times")
    cursor.execute("DELETE FROM sqlite_sequence")
    conn.commit()
    conn.close()
    print("✅ Existing data cleared")

def create_medications():
    """Create 10 medication schedules"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    medication_ids = []
    
    print("\n📝 Creating medications:")
    for i, med in enumerate(MEDICATIONS):
        hour, minute = TIMES[i % len(TIMES)]
        
        cursor.execute('''
            INSERT INTO medication_times 
            (hour, minute, medication_name, dosage, person_name, notes)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (hour, minute, med['name'], med['dosage'], med['person'], med['notes']))
        
        med_id = cursor.lastrowid
        medication_ids.append(med_id)
        print(f"  ✅ {med['name']} - {med['person']} at {hour:02d}:{minute:02d}")
    
    conn.commit()
    conn.close()
    return medication_ids

def create_logs(medication_ids):
    """Create 50 sample logs"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Get all medications
    cursor.execute('SELECT * FROM medication_times')
    medications = cursor.fetchall()
    
    log_count = 0
    now = datetime.now()
    
    print("\n📊 Creating logs:")
    
    # Create logs for the last 7 days
    for day in range(7):
        date = now - timedelta(days=day)
        
        # Create 5-10 logs per day
        for _ in range(random.randint(5, 10)):
            med = random.choice(medications)
            hour, minute = random.choice(TIMES)
            
            # Random time within the day
            sent_time = date.replace(
                hour=random.randint(0, 23),
                minute=random.randint(0, 59),
                second=random.randint(0, 59)
            )
            
            cursor.execute('''
                INSERT INTO medication_logs 
                (medication_id, medication_name, person_name, hour, minute, 
                 sent_time, dosage, notes, medecine_count, status, sent_by)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                med[0], med[3], med[5], hour, minute,
                sent_time.strftime('%Y-%m-%d %H:%M:%S'),
                med[4], f"Log #{log_count+1}",
                random.randint(1, 3),
                'sent' if random.random() < 0.9 else 'pending',
                'system' if random.random() < 0.8 else 'manual'
            ))
            
            log_count += 1
            if log_count % 10 == 0:
                print(f"  ✅ Created {log_count} logs...")
    
    conn.commit()
    conn.close()
    return log_count

def show_summary():
    """Show summary of created data"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Get counts
    cursor.execute("SELECT COUNT(*) FROM medication_times")
    med_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM medication_logs")
    log_count = cursor.fetchone()[0]
    
    # Show recent logs
    cursor.execute('''
        SELECT * FROM medication_logs 
        ORDER BY sent_time DESC LIMIT 5
    ''')
    recent_logs = cursor.fetchall()
    
    conn.close()
    
    print(f"\n📈 SUMMARY")
    print("-" * 40)
    print(f"✅ Medications: {med_count}")
    print(f"✅ Total Logs: {log_count}")
    
    print(f"\n📋 Recent Logs:")
    print("-" * 40)
    for i, log in enumerate(recent_logs):
        print(f"  {i+1}. {log[6]} - {log[2]} - {log[3]} (Count: {log[8]})")

def main():
    """Main function"""
    print("=" * 60)
    print("🏥 MEDICATION SYSTEM - SAMPLE DATA GENERATOR")
    print("=" * 60)
    
    # Initialize
    init_db()
    
    # Clear existing data
    response = input("\nClear existing data? (y/n): ").lower()
    if response == 'y':
        clear_data()
    
    # Create medications
    med_ids = create_medications()
    
    # Create logs
    log_count = create_logs(med_ids)
    
    # Show summary
    show_summary()
    
    print("\n" + "=" * 60)
    print("✅ SAMPLE DATA GENERATION COMPLETE")
    print("=" * 60)

if __name__ == "__main__":
    main()