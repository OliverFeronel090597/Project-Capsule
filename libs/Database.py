import sqlite3
from flask import g
from libs import Gvar
from datetime import datetime, timedelta
import json

DATA_LOG_FILE = 'medication_record_logs.db'


# ================================================================
#   DATABASE CONNECTION HANDLERS
# ================================================================
def get_db():
    """Get database connection (shared for all tables)"""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATA_LOG_FILE)
        db.row_factory = sqlite3.Row
    return db


def get_connection():
    """Get a new database connection (for non-Flask contexts)"""
    conn = sqlite3.connect(DATA_LOG_FILE)
    conn.row_factory = sqlite3.Row
    return conn


# ================================================================
#   DATABASE INITIALIZATION
# ================================================================
def init_db():
    """Initialize medication database tables with all required fields"""
    with Gvar.app.app_context():
        db = get_db()
        
        # Create tables with all fields (including person_name and medecine_count)
        db.executescript("""
            -- Main medication times table with person_name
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
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(hour, minute, medication_name, person_name)
            );

            -- Create index for faster queries
            CREATE INDEX IF NOT EXISTS idx_medication_times_time ON medication_times(hour, minute);
            CREATE INDEX IF NOT EXISTS idx_medication_times_active ON medication_times(is_active);

            -- Medication logs table with person_name and medecine_count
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
            );

            -- Create indexes for logs
            CREATE INDEX IF NOT EXISTS idx_logs_sent_time ON medication_logs(sent_time);
            CREATE INDEX IF NOT EXISTS idx_logs_medication ON medication_logs(medication_name);
            CREATE INDEX IF NOT EXISTS idx_logs_person ON medication_logs(person_name);

            -- Person detection logs table
            CREATE TABLE IF NOT EXISTS person_detection_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                medication_id INTEGER,
                medication_name TEXT NOT NULL,
                person_name TEXT DEFAULT 'Unknown',
                status TEXT NOT NULL,
                med_time TEXT,
                undetected_duration REAL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (medication_id) REFERENCES medication_times(id) ON DELETE SET NULL
            );

            -- Create indexes for person detection logs
            CREATE INDEX IF NOT EXISTS idx_person_detection_timestamp ON person_detection_logs(timestamp);
            CREATE INDEX IF NOT EXISTS idx_person_detection_status ON person_detection_logs(status);
            CREATE INDEX IF NOT EXISTS idx_person_detection_medication ON person_detection_logs(medication_name);

            -- Settings table for app configuration
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        db.commit()


# ================================================================
#   MEDICATION TIMES OPERATIONS
# ================================================================

def get_all_medications():
    """Get all active medications"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_times 
        WHERE is_active = 1 
        ORDER BY hour, minute
    ''')
    return cursor.fetchall()


def get_medication(med_id):
    """Get single medication by ID"""
    db = get_db()
    cursor = db.execute('SELECT * FROM medication_times WHERE id = ?', (med_id,))
    return cursor.fetchone()


def add_medication(hour, minute, medication_name, dosage, person_name='Unknown', notes=''):
    """Add new medication with person name"""
    db = get_db()
    cursor = db.execute('''
        INSERT INTO medication_times (hour, minute, medication_name, dosage, person_name, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (hour, minute, medication_name, dosage, person_name, notes))
    db.commit()
    return cursor.lastrowid


def update_medication(med_id, hour, minute, medication_name, dosage, person_name='Unknown', notes=''):
    """Update existing medication"""
    db = get_db()
    db.execute('''
        UPDATE medication_times 
        SET hour=?, minute=?, medication_name=?, dosage=?, person_name=?, notes=?, updated_at=CURRENT_TIMESTAMP
        WHERE id=?
    ''', (hour, minute, medication_name, dosage, person_name, notes, med_id))
    db.commit()


def delete_medication(med_id):
    """Soft delete medication"""
    db = get_db()
    db.execute('UPDATE medication_times SET is_active = 0 WHERE id = ?', (med_id,))
    db.commit()


def hard_delete_medication(med_id):
    """Permanently delete medication"""
    db = get_db()
    db.execute('DELETE FROM medication_times WHERE id = ?', (med_id,))
    db.commit()


# ================================================================
#   LOG OPERATIONS
# ================================================================

def add_log(medication_id, medication_name, person_name, hour, minute, dosage, notes='', medecine_count=1, sent_by='system'):
    """Add medication log entry with person name and count"""
    db = get_db()
    cursor = db.execute('''
        INSERT INTO medication_logs 
        (medication_id, medication_name, person_name, hour, minute, dosage, notes, medecine_count, sent_by)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (medication_id, medication_name, person_name, hour, minute, dosage, notes, medecine_count, sent_by))
    db.commit()
    return cursor.lastrowid


def log_person_detection_status(medication_id, medication_name, person_name, status, med_time, undetected_duration=None):
    """Log person detection status to database"""
    db = get_db()
    cursor = db.execute('''
        INSERT INTO person_detection_logs 
        (medication_id, medication_name, person_name, status, med_time, undetected_duration)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (medication_id, medication_name, person_name, status, med_time, undetected_duration))
    db.commit()
    return cursor.lastrowid


def get_recent_logs(limit=100):
    """Get recent medication logs"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_logs 
        ORDER BY sent_time DESC LIMIT ?
    ''', (limit,))
    return cursor.fetchall()


def get_recent_person_detection_logs(limit=100):
    """Get recent person detection logs"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        ORDER BY timestamp DESC LIMIT ?
    ''', (limit,))
    return cursor.fetchall()


def get_logs_by_date_range(start_date, end_date, limit=1000):
    """Get logs within date range"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_logs 
        WHERE sent_time BETWEEN ? AND ?
        ORDER BY sent_time DESC LIMIT ?
    ''', (start_date, end_date, limit))
    return cursor.fetchall()


def get_person_detection_logs_by_date_range(start_date, end_date, limit=1000):
    """Get person detection logs within date range"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        WHERE timestamp BETWEEN ? AND ?
        ORDER BY timestamp DESC LIMIT ?
    ''', (start_date, end_date, limit))
    return cursor.fetchall()


def get_logs_for_medication(med_id, limit=50):
    """Get logs for specific medication"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_logs 
        WHERE medication_id = ?
        ORDER BY sent_time DESC LIMIT ?
    ''', (med_id, limit))
    return cursor.fetchall()


def get_person_detection_logs_for_medication(med_id, limit=50):
    """Get person detection logs for specific medication"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        WHERE medication_id = ?
        ORDER BY timestamp DESC LIMIT ?
    ''', (med_id, limit))
    return cursor.fetchall()


def get_logs_for_person(person_name, limit=50):
    """Get logs for specific person"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_logs 
        WHERE person_name LIKE ?
        ORDER BY sent_time DESC LIMIT ?
    ''', (f'%{person_name}%', limit))
    return cursor.fetchall()


def get_person_detection_logs_for_person(person_name, limit=50):
    """Get person detection logs for specific person"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        WHERE person_name LIKE ?
        ORDER BY timestamp DESC LIMIT ?
    ''', (f'%{person_name}%', limit))
    return cursor.fetchall()


def get_today_logs():
    """Get today's medication logs"""
    today = datetime.now().strftime('%Y-%m-%d')
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_logs 
        WHERE DATE(sent_time) = ?
        ORDER BY sent_time DESC
    ''', (today,))
    return cursor.fetchall()


def get_today_person_detection_logs():
    """Get today's person detection logs"""
    today = datetime.now().strftime('%Y-%m-%d')
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        WHERE DATE(timestamp) = ?
        ORDER BY timestamp DESC
    ''', (today,))
    return cursor.fetchall()


def get_undetected_alerts(limit=100):
    """Get all undetected person alerts"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        WHERE status = 'undetected'
        ORDER BY timestamp DESC LIMIT ?
    ''', (limit,))
    return cursor.fetchall()


# ================================================================
#   STATISTICS
# ================================================================

def get_statistics():
    """Get system statistics"""
    db = get_db()
    
    # Total active medications
    total_meds = db.execute('SELECT COUNT(*) FROM medication_times WHERE is_active = 1').fetchone()[0]
    
    # Total logs
    total_logs = db.execute('SELECT COUNT(*) FROM medication_logs').fetchone()[0]
    
    # Total person detection logs
    total_person_logs = db.execute('SELECT COUNT(*) FROM person_detection_logs').fetchone()[0]
    
    # Today's logs
    today = datetime.now().strftime('%Y-%m-%d')
    today_logs = db.execute('SELECT COUNT(*) FROM medication_logs WHERE DATE(sent_time) = ?', (today,)).fetchone()[0]
    
    # Today's undetected alerts
    today_undetected = db.execute('''
        SELECT COUNT(*) FROM person_detection_logs 
        WHERE DATE(timestamp) = ? AND status = 'undetected'
    ''', (today,)).fetchone()[0]
    
    # Most used medication
    most_used = db.execute('''
        SELECT medication_name, COUNT(*) as count 
        FROM medication_logs 
        GROUP BY medication_name 
        ORDER BY count DESC 
        LIMIT 1
    ''').fetchone()
    
    # Most active person
    most_active_person = db.execute('''
        SELECT person_name, COUNT(*) as count 
        FROM medication_logs 
        WHERE person_name IS NOT NULL AND person_name != ''
        GROUP BY person_name 
        ORDER BY count DESC 
        LIMIT 1
    ''').fetchone()
    
    # Average undetected duration
    avg_undetected = db.execute('''
        SELECT AVG(undetected_duration) as avg_duration 
        FROM person_detection_logs 
        WHERE undetected_duration IS NOT NULL
    ''').fetchone()
    
    return {
        'total_medications': total_meds,
        'total_logs': total_logs,
        'total_person_logs': total_person_logs,
        'today_logs': today_logs,
        'today_undetected': today_undetected,
        'most_used': dict(most_used) if most_used else None,
        'most_active_person': dict(most_active_person) if most_active_person else None,
        'avg_undetected_duration': avg_undetected[0] if avg_undetected and avg_undetected[0] else 0
    }


# ================================================================
#   SETTINGS
# ================================================================

def get_setting(key, default=None):
    """Get setting value"""
    db = get_db()
    cursor = db.execute('SELECT value FROM settings WHERE key = ?', (key,))
    row = cursor.fetchone()
    return row['value'] if row else default


def set_setting(key, value):
    """Set setting value"""
    db = get_db()
    db.execute('''
        INSERT OR REPLACE INTO settings (key, value, updated_at)
        VALUES (?, ?, CURRENT_TIMESTAMP)
    ''', (key, str(value)))
    db.commit()


# ================================================================
#   SEARCH
# ================================================================

def search_logs(search_term, limit=100):
    """Search logs by medication name or person name"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM medication_logs 
        WHERE medication_name LIKE ? OR person_name LIKE ? OR notes LIKE ?
        ORDER BY sent_time DESC LIMIT ?
    ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%', limit))
    return cursor.fetchall()


def search_person_detection_logs(search_term, limit=100):
    """Search person detection logs by medication name or person name"""
    db = get_db()
    cursor = db.execute('''
        SELECT * FROM person_detection_logs 
        WHERE medication_name LIKE ? OR person_name LIKE ?
        ORDER BY timestamp DESC LIMIT ?
    ''', (f'%{search_term}%', f'%{search_term}%', limit))
    return cursor.fetchall()


# ================================================================
#   CLEANUP
# ================================================================

def cleanup_old_logs(days=30):
    """Delete logs older than specified days"""
    db = get_db()
    cutoff_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    
    # Delete old medication logs
    db.execute('DELETE FROM medication_logs WHERE DATE(sent_time) < ?', (cutoff_date,))
    
    # Delete old person detection logs
    db.execute('DELETE FROM person_detection_logs WHERE DATE(timestamp) < ?', (cutoff_date,))
    
    db.commit()
    return True


# ================================================================
#   TEARDOWN HANDLER
# ================================================================
def close_connection(exception):
    """Close database connection safely"""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


# Only register teardown if app exists (prevents crash at import)
if Gvar.app is not None:
    Gvar.app.teardown_appcontext(close_connection)


# ================================================================
#   BACKWARD COMPATIBILITY FUNCTIONS
# ================================================================
# These functions maintain compatibility with existing code

def fetch_times():
    """Fetch all medication schedules (backward compatibility)"""
    return get_all_medications()


def add_time(hour, minute, medication_name, dosage, notes, person_name='Unknown'):
    """Add medication time (backward compatibility)"""
    return add_medication(hour, minute, medication_name, dosage, person_name, notes)


def update_time(id, hour, minute, medication_name, dosage, notes, person_name='Unknown'):
    """Update medication time (backward compatibility)"""
    update_medication(id, hour, minute, medication_name, dosage, person_name, notes)


def delete_time(id):
    """Delete medication time (backward compatibility)"""
    delete_medication(id)


def log_medication_sent(medication_id, medication_name, hour, minute, dosage, notes, person_name='Unknown', medecine_count=1):
    """Log medication communication (backward compatibility)"""
    return add_log(medication_id, medication_name, person_name, hour, minute, dosage, notes, medecine_count, 'system')