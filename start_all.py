#!/usr/bin/env python3
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def start_app(app_path, name):
    print(f"Starting {name}...")
    try:
        process = subprocess.Popen([sys.executable, str(app_path)], cwd=app_path.parent)
        print(f"SUCCESS: {name} started")
        return process
    except Exception as e:
        print(f"ERROR: Failed to start {name}: {e}")
        return None

def main():
    project_root = Path(__file__).parent
    
    print("Starting Quantum-Secured Internet System")
    print("=" * 50)
    
    apps = [
        (project_root / 'websites' / 'traditional_whatsapp' / 'app.py', 'Traditional WhatsApp (Port 3000)'),
        (project_root / 'websites' / 'quantum_whatsapp' / 'app.py', 'Quantum WhatsApp (Port 3001)'),
        (project_root / 'websites' / 'penetration_platform' / 'app.py', 'Penetration Platform (Port 4000)'),
        (project_root / 'advanced_systems' / 'enterprise_whatsapp' / 'advanced_app.py', 'Enterprise WhatsApp (Port 4000)'),
        (project_root / 'advanced_systems' / 'quantum_enterprise' / 'quantum_enterprise_app.py', 'Quantum Enterprise (Port 5000)'),
        (project_root / 'advanced_systems' / 'advanced_pentest' / 'advanced_pentest_platform.py', 'Advanced Pentest (Port 6000)'),
        (project_root / 'advanced_systems' / 'quantum_blockchain' / 'quantum_blockchain_app.py', 'Quantum Blockchain (Port 7000)')
    ]
    
    processes = []
    
    for app_path, name in apps:
        if app_path.exists():
            process = start_app(app_path, name)
            if process:
                processes.append((process, name))
    
    print("\nApplications:")
    print("Traditional WhatsApp: http://localhost:3000")
    print("Quantum WhatsApp: http://localhost:3001")
    print("Penetration Platform: http://localhost:4000")
    print("Enterprise WhatsApp: http://localhost:4000")
    print("Quantum Enterprise: http://localhost:5000")
    print("Advanced Pentest: http://localhost:6000")
    print("Quantum Blockchain: http://localhost:7000")
    
    print("\nPress Ctrl+C to stop all services")
    
    try:
        time.sleep(3)
        webbrowser.open('http://localhost:3000')
        
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping all services...")
        for process, name in processes:
            try:
                process.terminate()
                print(f"Stopped {name}")
            except:
                pass

if __name__ == "__main__":
    main()
