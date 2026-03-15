import subprocess
import time
import requests
import shutil
import platform

from PyQt6.QtCore import QThread, pyqtSignal

class NgrokThread(QThread):
    """Thread to run NGROK tunnel"""
    log_signal = pyqtSignal(str)
    url_signal = pyqtSignal(str)
    error_signal = pyqtSignal(str)
    
    def __init__(self, port=5000, region='us', authtoken=None):
        super().__init__()
        self.port = port
        self.region = region
        self.authtoken = authtoken
        self.process = None
        self.is_running = False
        
    def run(self):
        """Start NGROK tunnel"""
        try:
            self.is_running = True
            
            # Check if ngrok is installed
            ngrok_path = shutil.which('ngrok')
            
            if not ngrok_path:
                self.error_signal.emit("NGROK_NOT_FOUND")
                self.log_signal.emit("❌ NGROK not found in system PATH")
                self.log_signal.emit("💡 Please install NGROK from https://ngrok.com/download")
                return
            
            # Check if ngrok is already running
            try:
                response = requests.get('http://127.0.0.1:4040/api/tunnels', timeout=2)
                if response.status_code == 200:
                    self.error_signal.emit("NGROK_ALREADY_RUNNING")
                    self.log_signal.emit("⚠️ NGROK is already running on this system")
                    return
            except:
                pass  # NGROK not running, good to start
            
            # Set authtoken if provided
            if self.authtoken and self.authtoken.strip():
                self.log_signal.emit("🔑 Configuring NGROK authtoken...")
                result = subprocess.run([ngrok_path, 'authtoken', self.authtoken], 
                             capture_output=True, text=True)
                if result.returncode != 0:
                    self.log_signal.emit(f"⚠️ Authtoken configuration issue: {result.stderr}")
            
            # Start ngrok tunnel
            self.log_signal.emit(f"🔄 Starting NGROK tunnel to port {self.port}...")
            self.log_signal.emit(f"🌎 Region: {self.region.upper()}")
            
            # Command to start ngrok
            cmd = [ngrok_path, 'http', str(self.port), '--region', self.region, '--log=stdout']
            
            # Start process
            if platform.system() == 'Windows':
                self.process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1,
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
            else:
                self.process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1
                )
            
            # Wait for ngrok to start
            time.sleep(3)
            
            # Try to get URL from ngrok API
            max_attempts = 15
            for attempt in range(max_attempts):
                try:
                    response = requests.get('http://127.0.0.1:4040/api/tunnels', timeout=5)
                    if response.status_code == 200:
                        data = response.json()
                        tunnels = data.get('tunnels', [])
                        for tunnel in tunnels:
                            if tunnel.get('proto') == 'https':
                                public_url = tunnel.get('public_url')
                                self.url_signal.emit(public_url)
                                self.log_signal.emit(f"✅ NGROK tunnel established!")
                                self.log_signal.emit(f"🔗 Public URL: {public_url}")
                                self.log_signal.emit(f"📊 Dashboard: http://127.0.0.1:4040")
                                break
                        break
                except requests.exceptions.ConnectionError:
                    if attempt < max_attempts - 1:
                        time.sleep(1)
                    else:
                        self.log_signal.emit("⚠️ Could not connect to NGROK API")
                except Exception as e:
                    self.log_signal.emit(f"⚠️ Error getting tunnel info: {e}")
                    time.sleep(1)
            
            # Continue reading output
            while self.is_running and self.process:
                if self.process.stdout:
                    output = self.process.stdout.readline()
                    if output:
                        self.log_signal.emit(f"NGROK: {output.strip()}")
                time.sleep(0.1)
                    
        except Exception as e:
            self.log_signal.emit(f"❌ NGROK error: {str(e)}")
            self.error_signal.emit(f"ERROR:{str(e)}")
    
    def stop(self):
        """Stop NGROK tunnel"""
        self.is_running = False
        if self.process:
            self.log_signal.emit("🛑 Stopping NGROK tunnel...")
            try:
                self.process.terminate()
                self.process.wait(timeout=5)
            except:
                try:
                    self.process.kill()
                except:
                    pass
            self.process = None
            self.log_signal.emit("✅ NGROK stopped")