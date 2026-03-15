import socket
from PyQt6.QtCore import QThread, pyqtSignal

class FlaskServerThread(QThread):
    """Thread to run Flask server"""
    log_signal = pyqtSignal(str)
    
    def __init__(self, host='0.0.0.0', port=5000, debug=False):
        super().__init__()
        self.host = host
        self.port = port
        self.debug = debug
        self.is_running = True
        
    def run(self):
        """Run Flask server"""
        try:
            self.log_signal.emit(f"🚀 Starting Flask server...")
            self.log_signal.emit(f"📡 Local URL: http://localhost:{self.port}")
            
            # Get local IP
            local_ip = self.get_local_ip()
            if local_ip:
                self.log_signal.emit(f"🌐 Network URL: http://{local_ip}:{self.port}")
            
            # Run Flask with custom logging
            import logging
            log = logging.getLogger('werkzeug')
            log.setLevel(logging.ERROR)
            
            # Start Flask
            app.run(
                host=self.host, 
                port=self.port, 
                debug=self.debug,
                threaded=True,
                use_reloader=False
            )
            
        except OSError as e:
            if "Address already in use" in str(e):
                self.log_signal.emit(f"❌ Port {self.port} is already in use!")
                self.log_signal.emit(f"💡 Try a different port or close the other application")
            else:
                self.log_signal.emit(f"❌ Flask server error: {str(e)}")
        except Exception as e:
            self.log_signal.emit(f"❌ Flask server error: {str(e)}")
    
    def get_local_ip(self):
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return None
    
    def stop(self):
        """Stop Flask server"""
        self.is_running = False
        self.log_signal.emit("🛑 Stopping Flask server...")
        # Flask doesn't have a clean shutdown method
        self.terminate()