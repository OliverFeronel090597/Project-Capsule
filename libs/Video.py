import cv2
import threading
from libs import Gvar

# Create global lock ONCE
if not hasattr(Gvar, "cap_lock"):
    Gvar.cap_lock = threading.Lock()

cap = None
camera_available = False
camera_error_count = 0


def init_camera():
    """Initialize camera with safe error handling."""
    global cap, camera_available, camera_error_count

    with Gvar.cap_lock:
        try:
            # If camera not started OR invalid → reinitialize
            if cap is None or not cap.isOpened():
                # Try several indices
                for i in range(3):
                    temp_cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)

                    if temp_cap.isOpened():
                        # Assign camera only when valid
                        cap = temp_cap

                        # Configure camera
                        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
                        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
                        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                        cap.set(cv2.CAP_PROP_FPS, 30)

                        camera_available = True
                        camera_error_count = 0
                        print(f"Camera initialized on index {i}")
                        return cap

                # If no index worked
                camera_available = False
                print("❌ No camera available")
                return None

            return cap

        except Exception as e:
            camera_available = False
            camera_error_count += 1
            print(f"❌ Camera initialization error: {e}")
            return None


def release_camera():
    """Safely release camera"""
    global cap
    with Gvar.cap_lock:
        if cap is not None:
            try:
                cap.release()
            except:
                pass
            cap = None