import sys
import serial
import serial.tools.list_ports
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QComboBox, QTextEdit, 
                             QLineEdit, QLabel, QMessageBox)
from PyQt6.QtCore import QThread, pyqtSignal, Qt, QTimer
from PyQt6.QtGui import QFont, QTextCursor

class SerialThread(QThread):
    """Separate thread for serial communication"""
    data_received = pyqtSignal(str)
    error_occurred = pyqtSignal(str)
    connection_changed = pyqtSignal(bool)

    def __init__(self):
        super().__init__()
        self.serial_port = None
        self.is_running = False
        self.baudrate = 9600
        self.port = None

    def connect_serial(self, port, baudrate=9600):
        """Connect to serial port"""
        self.port = port
        self.baudrate = baudrate
        self.is_running = True
        
        if not self.isRunning():
            self.start()

    def disconnect_serial(self):
        """Disconnect from serial port"""
        self.is_running = False
        if self.serial_port and self.serial_port.is_open:
            self.serial_port.close()
        self.connection_changed.emit(False)

    def send_data(self, data):
        """Send data through serial port"""
        if self.serial_port and self.serial_port.is_open:
            try:
                self.serial_port.write(data.encode())
            except Exception as e:
                self.error_occurred.emit(f"Send error: {str(e)}")

    def run(self):
        """Main thread loop for reading serial data"""
        try:
            self.serial_port = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=1
            )
            self.connection_changed.emit(True)
            
            while self.is_running:
                if self.serial_port.in_waiting:
                    try:
                        data = self.serial_port.readline().decode().strip()
                        if data:
                            self.data_received.emit(data)
                    except Exception as e:
                        self.error_occurred.emit(f"Read error: {str(e)}")
                else:
                    self.msleep(100)  # Prevent CPU overuse
                    
        except Exception as e:
            self.error_occurred.emit(f"Connection error: {str(e)}")
            self.connection_changed.emit(False)
        finally:
            if self.serial_port and self.serial_port.is_open:
                self.serial_port.close()

class SerialMonitor(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.serial_thread = SerialThread()
        self.init_ui()
        self.connect_signals()
        
        # Default baud rate
        self.baud_combo.setCurrentText("9600")

    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Serial Port Monitor")
        self.setGeometry(100, 100, 800, 600)
        
        # Apply QSS styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2b2b2b;
            }
            QWidget {
                background-color: #2b2b2b;
                color: #ffffff;
                font-family: 'Consolas', 'Monaco', monospace;
            }
            QPushButton {
                background-color: #4a4a4a;
                border: 1px solid #5a5a5a;
                border-radius: 3px;
                padding: 5px 10px;
                font-size: 12px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #5a5a5a;
            }
            QPushButton:pressed {
                background-color: #3a3a3a;
            }
            QPushButton:disabled {
                background-color: #3a3a3a;
                color: #6a6a6a;
            }
            QComboBox {
                background-color: #4a4a4a;
                border: 1px solid #5a5a5a;
                border-radius: 3px;
                padding: 3px;
                min-width: 100px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #ffffff;
                margin-right: 5px;
            }
            QComboBox QAbstractItemView {
                background-color: #4a4a4a;
                border: 1px solid #5a5a5a;
            }
            QTextEdit, QLineEdit {
                background-color: #3a3a3a;
                border: 1px solid #5a5a5a;
                border-radius: 3px;
                padding: 5px;
                font-family: 'Consolas', 'Monaco', monospace;
            }
            QLineEdit:focus, QTextEdit:focus {
                border: 1px solid #7a7a7a;
            }
            QLabel {
                font-size: 12px;
                font-weight: bold;
            }
            QStatusBar {
                background-color: #3a3a3a;
                color: #ffffff;
            }
        """)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Connection section
        conn_layout = QHBoxLayout()
        
        self.port_combo = QComboBox()
        self.port_combo.setMinimumWidth(150)
        
        self.baud_combo = QComboBox()
        baud_rates = ['9600', '19200', '38400', '57600', '115200']
        self.baud_combo.addItems(baud_rates)
        
        self.scan_btn = QPushButton("Scan Ports")
        self.connect_btn = QPushButton("Connect")
        self.disconnect_btn = QPushButton("Disconnect")
        self.disconnect_btn.setEnabled(False)
        
        conn_layout.addWidget(QLabel("Port:"))
        conn_layout.addWidget(self.port_combo)
        conn_layout.addWidget(QLabel("Baud Rate:"))
        conn_layout.addWidget(self.baud_combo)
        conn_layout.addWidget(self.scan_btn)
        conn_layout.addWidget(self.connect_btn)
        conn_layout.addWidget(self.disconnect_btn)
        conn_layout.addStretch()
        
        main_layout.addLayout(conn_layout)

        # Received data display
        self.received_text = QTextEdit()
        self.received_text.setReadOnly(True)
        self.received_text.setMinimumHeight(300)
        main_layout.addWidget(QLabel("Received Data:"))
        main_layout.addWidget(self.received_text)

        # Command sending section
        cmd_layout = QHBoxLayout()
        self.command_input = QLineEdit()
        self.command_input.setPlaceholderText("Enter command to send...")
        self.send_btn = QPushButton("Send Command")
        self.clear_btn = QPushButton("Clear Display")
        
        cmd_layout.addWidget(QLabel("Command:"))
        cmd_layout.addWidget(self.command_input)
        cmd_layout.addWidget(self.send_btn)
        cmd_layout.addWidget(self.clear_btn)
        
        main_layout.addLayout(cmd_layout)

        # Status bar
        self.statusBar().showMessage("Disconnected")
        
        # Initial port scan
        self.scan_ports()

    def connect_signals(self):
        """Connect all signals and slots"""
        self.scan_btn.clicked.connect(self.scan_ports)
        self.connect_btn.clicked.connect(self.connect_serial)
        self.disconnect_btn.clicked.connect(self.disconnect_serial)
        self.send_btn.clicked.connect(self.send_command)
        self.clear_btn.clicked.connect(self.clear_display)
        self.command_input.returnPressed.connect(self.send_command)
        
        # Thread signals
        self.serial_thread.data_received.connect(self.on_data_received)
        self.serial_thread.error_occurred.connect(self.on_error)
        self.serial_thread.connection_changed.connect(self.on_connection_changed)

    def scan_ports(self):
        """Scan for available serial ports"""
        self.port_combo.clear()
        ports = serial.tools.list_ports.comports()
        
        if ports:
            for port in ports:
                self.port_combo.addItem(f"{port.device} - {port.description}")
        else:
            self.port_combo.addItem("No ports found")

    def connect_serial(self):
        """Connect to selected serial port"""
        if self.port_combo.currentText() and "No ports" not in self.port_combo.currentText():
            port = self.port_combo.currentText().split(" - ")[0]
            baudrate = int(self.baud_combo.currentText())
            
            self.serial_thread.connect_serial(port, baudrate)
            self.statusBar().showMessage(f"Connecting to {port}...")

    def disconnect_serial(self):
        """Disconnect from serial port"""
        self.serial_thread.disconnect_serial()
        self.statusBar().showMessage("Disconnected")

    def send_command(self):
        """Send command from input field"""
        command = self.command_input.text().strip()
        if command and self.serial_thread.is_running:
            self.serial_thread.send_data(command + "\n")
            # Display sent command in received text
            self.received_text.append(f"<span style='color: #88ff88;'>&gt;&gt;&gt; {command}</span>")
            self.command_input.clear()
        elif not self.serial_thread.is_running:
            QMessageBox.warning(self, "Warning", "Not connected to any port!")

    def clear_display(self):
        """Clear the received text display"""
        self.received_text.clear()

    def on_data_received(self, data):
        """Handle received serial data"""
        self.received_text.append(f"<span style='color: #ffffff;'>{data}</span>")
        # Auto-scroll to bottom
        cursor = self.received_text.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.received_text.setTextCursor(cursor)

    def on_error(self, error_msg):
        """Handle serial errors"""
        self.received_text.append(f"<span style='color: #ff8888;'>Error: {error_msg}</span>")
        QMessageBox.critical(self, "Error", error_msg)

    def on_connection_changed(self, connected):
        """Update UI based on connection state"""
        self.connect_btn.setEnabled(not connected)
        self.disconnect_btn.setEnabled(connected)
        self.send_btn.setEnabled(connected)
        self.command_input.setEnabled(connected)
        
        if connected:
            self.statusBar().showMessage(f"Connected to {self.port_combo.currentText()}")
        else:
            self.statusBar().showMessage("Disconnected")

    def closeEvent(self, event):
        """Handle application close event"""
        self.serial_thread.disconnect_serial()
        self.serial_thread.wait()  # Wait for thread to finish
        event.accept()

def main():
    app = QApplication(sys.argv)
    
    # Set application-wide font
    font = QFont("Consolas", 10)
    app.setFont(font)
    
    window = SerialMonitor()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()