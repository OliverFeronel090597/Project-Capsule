import subprocess
import os
import platform

# ========= USER CONFIG =========
script_path = "Project Capsule.py"
icon_path = "image copy.png"
output_dir = "EXE"
output_file = "Project Capsule_V.1.0.0"

def is_windows():
    return platform.system().lower() == "windows"

# ========= PYINSTALLER COMMAND =========
pyinstaller_command = [
    "pyinstaller",
    "--noconfirm",
    "--onefile",
    "--windowed",
    f"--name={output_file}",
    f"--icon={icon_path}",

    # Main script
    script_path,

    # PyQt fixes
    "--hidden-import=PyQt6",
    "--hidden-import=PyQt6.QtCore",
    "--hidden-import=PyQt6.QtGui",
    "--hidden-import=PyQt6.QtWidgets",
    "--collect-all=PyQt6",

    # Flask & Jinja
    "--hidden-import=flask",
    "--hidden-import=jinja2",
    "--hidden-import=werkzeug",

    # OpenCV
    "--hidden-import=cv2",
    "--hidden-import=cv2.data",
]

# Output folder
pyinstaller_command.append(f"--distpath={output_dir}")

# ========= RUN BUILD =========
print("\n🔧 Building EXE with command:")
for line in pyinstaller_command:
    print(" ", line)

try:
    subprocess.run(pyinstaller_command, check=True)
    print("\n✅ Build successful! EXE created.")
except Exception as e:
    print(f"\n❌ Build failed: {e}")