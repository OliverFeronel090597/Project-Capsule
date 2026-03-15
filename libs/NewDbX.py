# libs/NewDbX.py
import sqlite3
import os
from typing import Optional, Tuple, Union

class DatabaseConnector:
    def __init__(self):
        self.base_path = "."
        self.db_path = os.path.join(self.base_path, "medication_record_logs.db")
        self._create_tables_if_not_exist()

    # -----------------------------
    # DB CONNECT
    # -----------------------------
    def connect(self) -> Optional[sqlite3.Connection]:
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # dict-like access
            conn.execute("PRAGMA foreign_keys = ON")
            return conn
        except sqlite3.Error:
            return None

    # -----------------------------
    # INIT TABLES
    # -----------------------------
    def _create_tables_if_not_exist(self):
        # Match exactly your schema
        schema = {
            "medication_times": [
                "id INTEGER PRIMARY KEY AUTOINCREMENT",
                "hour INTEGER NOT NULL",
                "minute INTEGER NOT NULL",
                "medication_name TEXT NOT NULL",
                "dosage TEXT",
                "person_name TEXT DEFAULT 'Unknown'",
                "notes TEXT",
                "is_active INTEGER DEFAULT 1",
                "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP",
                "updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP",
                "UNIQUE(hour, minute, medication_name, person_name)"
            ],
            "medication_logs": [
                "id INTEGER PRIMARY KEY AUTOINCREMENT",
                "medication_id INTEGER",
                "medication_name TEXT NOT NULL",
                "person_name TEXT DEFAULT 'Unknown'",
                "hour INTEGER NOT NULL",
                "minute INTEGER NOT NULL",
                "sent_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP",
                "dosage TEXT",
                "notes TEXT",
                "medecine_count INTEGER DEFAULT 1",
                "status TEXT DEFAULT 'sent'",
                "sent_by TEXT DEFAULT 'system'",
                "FOREIGN KEY (medication_id) REFERENCES medication_times(id) ON DELETE SET NULL"
            ]
        }

        with self.connect() as conn:
            if not conn:
                return
            for table, cols in schema.items():
                conn.execute(f"CREATE TABLE IF NOT EXISTS {table} ({', '.join(cols)})")
            conn.commit()

    # -----------------------------
    # GENERIC QUERY EXECUTION
    # -----------------------------
    def execute_query(
        self,
        query: str,
        params: Tuple = (),
        fetch_one: bool = False,
        fetch_all: bool = False
    ):
        with self.connect() as conn:
            if not conn:
                return None
            cursor = conn.cursor()
            try:
                cursor.execute(query, params)
                if fetch_one:
                    return cursor.fetchone()
                if fetch_all:
                    return cursor.fetchall()
                conn.commit()
            except sqlite3.Error:
                return None

    # -----------------------------
    # MEDICATION FUNCTIONS
    # -----------------------------
    def get_all_medications(self):
        """Return all active medication schedules."""
        return self.execute_query(
            """
            SELECT * FROM medication_times 
            WHERE is_active = 1
            ORDER BY hour, minute
            """,
            fetch_all=True
        )

    def get_medication(self, med_id: int):
        return self.execute_query(
            "SELECT * FROM medication_times WHERE id = ?",
            (med_id,),
            fetch_one=True
        )

    def add_log(
        self,
        medication_id: int,
        medication_name: str,
        person_name: str,
        hour: int,
        minute: int,
        dosage: str,
        notes: str = "",
        medecine_count: int = 1,
        sent_by: str = "system",
        status: str = "sent"
    ):
        return self.execute_query(
            """
            INSERT INTO medication_logs 
            (medication_id, medication_name, person_name, hour, minute, dosage,
             notes, medecine_count, sent_by, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (medication_id, medication_name, person_name, hour, minute,
             dosage, notes, medecine_count, sent_by, status)
        )