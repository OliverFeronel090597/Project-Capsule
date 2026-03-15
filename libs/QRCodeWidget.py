import qrcode

# PyQt6 imports
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel 

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PIL.ImageQt import ImageQt

class QRCodeWindow(QWidget):
    """Window to display QR code"""
    def __init__(self, url):
        super().__init__()
        self.setWindowTitle("QR Code - Scan to Access")
        self.setGeometry(200, 200, 350, 400)

        self.setStyleSheet("""
            QWidget { background-color: white; }
            QLabel { color: #333; }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #45a049; }
        """)

        layout = QVBoxLayout()

        # Title
        title = QLabel("📱 Scan QR Code")
        title.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        # Generate QR code
        try:
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)

            # Force RGB (Qt6 requires this)
            img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

            # Convert PIL → QPixmap
            qimage = ImageQt(img)
            pixmap = QPixmap.fromImage(qimage)

            scaled = pixmap.scaled(
                300, 300,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            qr_label = QLabel()
            qr_label.setPixmap(scaled)
            qr_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(qr_label)

        except Exception as e:
            err = QLabel(f"Error generating QR code:\n{e}")
            err.setStyleSheet("color: red; padding: 20px;")
            err.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(err)

        # URL text
        url_label = QLabel(f"<b>{url}</b>")
        url_label.setWordWrap(True)
        url_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        url_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        url_label.setStyleSheet("padding: 10px; font-size: 12px; color: #666;")
        layout.addWidget(url_label)

        # Instructions
        inst = QLabel("Scan with your phone camera\nto access the medication system")
        inst.setAlignment(Qt.AlignmentFlag.AlignCenter)
        inst.setStyleSheet("color: #666; font-size: 11px; padding: 5px;")
        layout.addWidget(inst)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.close)
        layout.addWidget(close_btn)

        self.setLayout(layout)
