import subprocess
import time
import sys
import os

def run_pro():
    print("STARTING SOC ASSISTANT PRO...")
    
    # Path to your venv python
    venv_python = os.path.join("venv", "Scripts", "python.exe")
    
    # 1. Start the Backend (FastAPI)
    print("Launching Intelligence API...")
    backend_proc = subprocess.Popen([venv_python, "6_backend_api.py"])
    
    # 2. Wait for backend to warm up
    time.sleep(3)
    
    # 3. Start the Frontend (Next.js)
    print("Launching Dashboard UI...")
    try:
        # We need shell=True on Windows for npm
        frontend_proc = subprocess.Popen(["npm", "run", "dev"], cwd="frontend", shell=True)
        
        print("\n" + "="*50)
        print("SYSTEM READY!")
        print("Backend API: http://localhost:8000")
        print("Frontend UI:  http://localhost:3000")
        print("="*50 + "\n")
        
        # Keep the script running
        backend_proc.wait()
        frontend_proc.wait()
        
    except KeyboardInterrupt:
        print("\n🛑 SHUTTING DOWN...")
        backend_proc.terminate()
        frontend_proc.terminate()
        sys.exit(0)

if __name__ == "__main__":
    run_pro()
