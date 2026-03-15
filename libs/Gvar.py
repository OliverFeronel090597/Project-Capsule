import threading
from flask import Flask

app = Flask(__name__)

# MUST be created immediately during import
cap_lock = threading.Lock()

# Any other globals...
patient_detected = False