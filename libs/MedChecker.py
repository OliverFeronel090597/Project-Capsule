# libs/MedChecker.py
from PyQt6.QtCore import QThread, pyqtSignal
import time
from datetime import datetime
from libs import Gvar
from libs.TextToSpeach import speak_text
from libs.NewDbX import DatabaseConnector

class MedCheck(QThread):
    """Medication checker thread with patient detection and greetings."""
    message = pyqtSignal(str)
    serial_command = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.running = True
        self.db = DatabaseConnector()
        self.absence_start_time = None   # Countdown start when med time active
        self.absence_alerted = False     # Alert once if no patient
        self.greeted = False             # Greet once when patient seen
        self.log_already = False

        self.has_despense = False

    def run(self):
        while self.running:
            now = datetime.now()
            curr_h, curr_m = now.hour, now.minute

            # ----------------------------
            # Check current active meds
            # ----------------------------
            meds = self.db.get_all_medications()
            if meds:
                for row in meds:
                    #  Eterate to med time's
                    med_id = row["id"]
                    hour = row["hour"]
                    minute = row["minute"]
                    med_name = row["medication_name"]
                    dosage = row["dosage"] or ""
                    person_name = row["person_name"] or ""
                    notes = row["notes"] or ""
                
                    if curr_h == hour and curr_m == minute: # will do anything inside here
                        print(f"MED TIME MATCH → {med_name} @ {hour:02d}:{minute:02d} for {person_name}") 
                        if not self.greeted:
                            speak_text(f"Medication Time {person_name}")

                        if not self.has_despense:
                            #We Despensing 1 time at a time only
                            self.serial_command.emit("med time")
                            speak_text(f"Despensing medicine")
                            self.has_despense = True


                    else:
                        self.greeted = False
                        self.has_despense = False           
                    



            # if meds:
            #     for row in meds:
            #         #  Eterate to med time's
            #         med_id = row["id"]
            #         hour = row["hour"]
            #         minute = row["minute"]
            #         med_name = row["medication_name"]
            #         dosage = row["dosage"] or ""
            #         person_name = row["person_name"] or ""
            #         notes = row["notes"] or ""

            #         # If current time matches medication schedule
            #         if curr_h == hour and curr_m == minute:
            #             print(f"MED TIME MATCH → {med_name} @ {hour:02d}:{minute:02d} for {person_name}")

            #             if Gvar.patient_detected:
            #                 pass
            #             else:
            #                 pass

            #             # Add log once
            #             if not self.log_already:
            #                 self.db.add_log(
            #                     medication_id=med_id,
            #                     medication_name=med_name,
            #                     person_name=person_name,
            #                     hour=hour,
            #                     minute=minute,
            #                     dosage=dosage,
            #                     notes=notes,
            #                     medecine_count=1,
            #                     sent_by="system",
            #                     status="Patient not Visible"
            #                 )
            #                 self.log_already = True

            #             # ----------------------------
            #             # Patient detection countdown
            #             # ----------------------------
            #             if Gvar.patient_detected:
            #                 if not self.greeted:
            #                     msg = f"Hello {person_name}, it's time to take {med_name}"
            #                     print(msg)
            #                     speak_text(msg)
            #                     self.greeted = True
            #                 self.absence_start_time = None
            #                 self.absence_alerted = False
            #             else:
            #                 # Start countdown if not already started
            #                 if self.absence_start_time is None:
            #                     self.absence_start_time = time.time()

            #                 # Check if >10 seconds absent
            #                 if time.time() - self.absence_start_time > 10 and not self.absence_alerted:
            #                     msg = f"No patient detected for {person_name} for 10 seconds"
            #                     print(msg)
            #                     speak_text(msg)
            #                     self.absence_alerted = True

            #         else:
            #             self.log_already = False
            #             self.greeted = False
            #             self.absence_start_time = None
            #             self.absence_alerted = False

            time.sleep(1)

    def stop(self):
        self.running = False
        print("MedCheck: Stopped")