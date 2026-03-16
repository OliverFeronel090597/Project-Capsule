# libs/MedChecker.py
from PyQt6.QtCore import QThread, pyqtSignal
import time
from datetime import datetime
from libs import Gvar
from libs.TextToSpeach import speak_text
from libs.NewDbX import DatabaseConnector

class MedCheck(QThread):
    """Medication checker thread with controlled dispensing, logging and greeting."""
    message = pyqtSignal(str)
    serial_command = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.running = True
        self.db = DatabaseConnector()

        self.reset_state()
        self.last_warn_ts = 0  # avoid speech spam

    # -------------------------
    # State Reset Per Med Cycle
    # -------------------------
    def reset_state(self):
        self.greeted = False
        self.dispensed = False
        self.logged_visible = False
        self.logged_not_visible = False

        # NEW SMS STATE
        self.msg_sent_not_visible = False
        self.msg_sent_taken = False

    # -------------------------
    # Safe DB Log Wrapper
    # -------------------------
    def log_status(self, med_id, med_name, person_name, hour, minute, dosage, notes, status):
        self.db.add_log(
            medication_id=med_id,
            medication_name=med_name,
            person_name=person_name,
            hour=hour,
            minute=minute,
            dosage=dosage,
            notes=notes,
            medecine_count=1,
            sent_by="system",
            status=status
        )

    # -------------------------
    # Thread Loop
    # -------------------------
    def run(self):
        prev_minute = -1

        while self.running:
            now = datetime.now()
            curr_h, curr_m = now.hour, now.minute
            meds = self.db.get_all_medications()

            # Minute changed -> reset state
            if curr_m != prev_minute:
                self.reset_state()
                prev_minute = curr_m

            if meds:
                for row in meds:
                    med_id = row["id"]
                    hour = row["hour"]
                    minute = row["minute"]
                    med_name = row["medication_name"]
                    dosage = row["dosage"] or ""
                    person_name = row["person_name"] or ""
                    notes = row["notes"] or ""

                    # MED TIME MATCH
                    if curr_h == hour and curr_m == minute:

                        # GREETING (once)
                        if not self.greeted:
                            speak_text(f"Medication time {person_name}")
                            self.greeted = True

                        # DISPENSE (once)
                        if not self.dispensed:
                            self.serial_command.emit("med time")
                            speak_text("Dispensing medicine")
                            self.dispensed = True

                        # PATIENT VISIBLE
                        if Gvar.patient_detected:

                            if not self.logged_visible:
                                self.log_status(
                                    med_id, med_name, person_name,
                                    hour, minute, dosage, notes,
                                    "Patient Visible"
                                )
                                self.logged_visible = True

                            # SEND MESSAGE: patient finally took meds
                            if not self.msg_sent_taken:
                                self.serial_command.emit(f"msg <{person_name} has taken the medicine>")
                                self.msg_sent_taken = True

                        # PATIENT NOT VISIBLE
                        else:
                            if not self.logged_not_visible and not self.logged_visible:
                                self.log_status(
                                    med_id, med_name, person_name,
                                    hour, minute, dosage, notes,
                                    "Patient not Visible"
                                )
                                self.logged_not_visible = True

                            # SPEAK (max every 10s)
                            if time.time() - self.last_warn_ts > 10:
                                speak_text(f"Please take your {med_name} {person_name}")
                                self.last_warn_ts = time.time()

                            # SEND MESSAGE ONCE
                            if not self.msg_sent_not_visible:
                                self.serial_command.emit(
                                    f"msg <{person_name} not taking medicine>"
                                )
                                self.msg_sent_not_visible = True

            time.sleep(1)

    def stop(self):
        self.running = False
        print("MedCheck: Stopped")