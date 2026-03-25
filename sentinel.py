# sentinel.py
import subprocess
import sys

def monitor_target(file_path):
    try:
        result = subprocess.run(
            [sys.executable, file_path],
            capture_output=True,
            text=True,
            check=True
        )
        return None  # No crash
    except subprocess.CalledProcessError as e:
        print(f"⚠️ CRASH DETECTED in {file_path}")
        # WE ADDED 'file_path' BELOW:
        return {
            "file_path": file_path, 
            "error_message": e.stderr,
            "exit_code": e.returncode,
            "source_code": open(file_path, 'r').read()
        }