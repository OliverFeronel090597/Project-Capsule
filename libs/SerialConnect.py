import serial
import serial.tools.list_ports
from PyQt6.QtCore import QThread, pyqtSignal, QObject
import platform
import glob


# ============================================================
#   COM PORT SCANNER (NON-BLOCKING)
# ============================================================
class COMPortScanner(QThread):
    ports_found = pyqtSignal(list)   # emits ["COM1", "COM2", ...]

    def run(self):
        ports = []
        try:
            for p in serial.tools.list_ports.comports():
                ports.append(p.device)
        except Exception:
            ports = self._fallback_scan()

        self.ports_found.emit(ports)

    def _fallback_scan(self):
        ports = []
        if platform.system() == "Windows":
            for i in range(1, 257):
                port = f"COM{i}"
                try:
                    s = serial.Serial(port)
                    s.close()
                    ports.append(port)
                except:
                    pass
        else:
            patterns = ['/dev/ttyUSB*', '/dev/ttyACM*', '/dev/ttyS*', '/dev/cu.*']
            for pattern in patterns:
                ports.extend(glob.glob(pattern))
        return ports


# ============================================================
#   SERIAL COMMUNICATION (SEND / RECEIVE)
# ============================================================
class SerialComm(QObject):
    rx_signal = pyqtSignal(str)
    error_signal = pyqtSignal(str)
    connected_signal = pyqtSignal(str)
    disconnected_signal = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.ser = None
        self.reader_thread = None

    # -------------------- OPEN --------------------
    def open(self, port, baud=115200, timeout=1):
        try:
            self.ser = serial.Serial(port, baud, timeout=timeout)
        except Exception as e:
            self.error_signal.emit(str(e))
            return False

        self.reader_thread = SerialReader(self.ser)
        self.reader_thread.data_received.connect(self.rx_signal.emit)
        self.reader_thread.error_signal.connect(self.error_signal.emit)
        self.reader_thread.start()

        self.connected_signal.emit(port)
        return True

    # -------------------- CLOSE --------------------
    def close(self):
        try:
            if self.reader_thread:
                self.reader_thread.stop()
                self.reader_thread = None
            if self.ser and self.ser.is_open:
                port = self.ser.port
                self.ser.close()
                self.disconnected_signal.emit(port)
        except Exception:
            pass

    # -------------------- SEND --------------------
    def send(self, data: str):
        if not self.ser or not self.ser.is_open:
            self.error_signal.emit("Port not open")
            return False

        try:
            if not data.endswith("\n"):
                data += "\n"
            self.ser.write(data.encode())
            return True
        except Exception as e:
            self.error_signal.emit(str(e))
            return False


# ============================================================
#   SERIAL READER THREAD (NON-BLOCKING)
# ============================================================
class SerialReader(QThread):
    data_received = pyqtSignal(str)
    error_signal = pyqtSignal(str)

    def __init__(self, ser):
        super().__init__()
        self.ser = ser
        self.running = True

    def run(self):
        while self.running:
            try:
                if self.ser.in_waiting > 0:
                    line = self.ser.readline().decode(errors="ignore").strip()
                    if line:
                        self.data_received.emit(line)
            except Exception as e:
                self.error_signal.emit(str(e))
                break

    def stop(self):
        self.running = False
        self.wait()


# ============================================================
#   USAGE EXAMPLE
# ============================================================
"""
scanner = COMPortScanner()
scanner.ports_found.connect(lambda ports: print("Found:", ports))
scanner.start()

ser = SerialComm()

ser.connected_signal.connect(lambda p: print("Connected:", p))
ser.disconnected_signal.connect(lambda p: print("Disconnected:", p))
ser.rx_signal.connect(lambda data: print("RX:", data))
ser.error_signal.connect(lambda err: print("ERR:", err))

ser.open("COM5", 115200)
ser.send("HELLO PIC")
"""