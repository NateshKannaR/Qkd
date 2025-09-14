#!/usr/bin/env python3
"""
Fix all code issues without Unicode problems
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def fix_quantum_whatsapp():
    """Fix quantum WhatsApp imports"""
    app_path = project_root / "websites" / "quantum_whatsapp" / "app.py"
    
    with open(app_path, 'r') as f:
        content = f.read()
    
    # Add path fix at the top
    path_fix = """import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

"""
    
    if "project_root = Path(__file__)" not in content:
        content = path_fix + content
        
        with open(app_path, 'w') as f:
            f.write(content)
    
    print("Fixed quantum WhatsApp imports")

def fix_enterprise_whatsapp():
    """Fix enterprise WhatsApp missing import"""
    app_path = project_root / "advanced_systems" / "enterprise_whatsapp" / "advanced_app.py"
    
    with open(app_path, 'r') as f:
        content = f.read()
    
    # Add missing import
    if "import re" not in content:
        content = "import re\n" + content
        
        with open(app_path, 'w') as f:
            f.write(content)
    
    print("Fixed enterprise WhatsApp imports")

def fix_quantum_enterprise():
    """Fix quantum enterprise imports"""
    app_path = project_root / "advanced_systems" / "quantum_enterprise" / "quantum_enterprise_app.py"
    
    with open(app_path, 'r') as f:
        content = f.read()
    
    # Add path fix at the top
    path_fix = """import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

"""
    
    if "project_root = Path(__file__)" not in content:
        content = path_fix + content
        
        with open(app_path, 'w') as f:
            f.write(content)
    
    print("Fixed quantum enterprise imports")

def fix_advanced_pentest():
    """Fix advanced pentest imports"""
    app_path = project_root / "advanced_systems" / "advanced_pentest" / "advanced_pentest_platform.py"
    
    with open(app_path, 'r') as f:
        content = f.read()
    
    # Add missing imports and fix problematic ones
    fixes = [
        ("import nmap", "# import nmap  # Optional"),
        ("import scapy.all as scapy", "# import scapy.all as scapy  # Optional"),
        ("self.port_scanner = nmap.PortScanner()", "# self.port_scanner = None  # Disabled")
    ]
    
    for old, new in fixes:
        content = content.replace(old, new)
    
    # Add missing re import
    if "import re" not in content:
        content = "import re\n" + content
    
    with open(app_path, 'w') as f:
        f.write(content)
    
    print("Fixed advanced pentest imports")

def fix_quantum_blockchain():
    """Fix quantum blockchain imports"""
    app_path = project_root / "advanced_systems" / "quantum_blockchain" / "quantum_blockchain_app.py"
    
    with open(app_path, 'r') as f:
        content = f.read()
    
    # Add path fix at the top
    path_fix = """import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

"""
    
    if "project_root = Path(__file__)" not in content:
        content = path_fix + content
        
        with open(app_path, 'w') as f:
            f.write(content)
    
    print("Fixed quantum blockchain imports")

def create_missing_templates():
    """Create all missing HTML templates"""
    
    templates = [
        {
            'dir': project_root / "advanced_systems" / "enterprise_whatsapp" / "templates",
            'file': "enterprise_whatsapp.html",
            'content': """<!DOCTYPE html>
<html>
<head>
    <title>Enterprise WhatsApp</title>
    <style>
        body { font-family: Arial, sans-serif; background: #1a1a1a; color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; color: #007bff; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Enterprise WhatsApp</h1>
            <p>Advanced Security Features</p>
        </div>
    </div>
</body>
</html>"""
        },
        {
            'dir': project_root / "advanced_systems" / "quantum_enterprise" / "templates",
            'file': "quantum_enterprise.html",
            'content': """<!DOCTYPE html>
<html>
<head>
    <title>Quantum Enterprise</title>
    <style>
        body { font-family: Arial, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Quantum Enterprise</h1>
            <p>Ultimate Quantum Security</p>
        </div>
    </div>
</body>
</html>"""
        },
        {
            'dir': project_root / "advanced_systems" / "advanced_pentest" / "templates",
            'file': "advanced_pentest.html",
            'content': """<!DOCTYPE html>
<html>
<head>
    <title>Advanced Penetration Testing</title>
    <style>
        body { font-family: 'Courier New', monospace; background: #0a0a0a; color: #00ff00; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; color: #ff0000; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Advanced Penetration Testing</h1>
            <p>AI-Powered Security Assessment</p>
        </div>
    </div>
</body>
</html>"""
        },
        {
            'dir': project_root / "advanced_systems" / "quantum_blockchain" / "templates",
            'file': "quantum_blockchain.html",
            'content': """<!DOCTYPE html>
<html>
<head>
    <title>Quantum Blockchain</title>
    <style>
        body { font-family: Arial, sans-serif; background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%); color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Quantum Blockchain</h1>
            <p>Next Generation Blockchain</p>
        </div>
    </div>
</body>
</html>"""
        }
    ]
    
    for template in templates:
        template['dir'].mkdir(parents=True, exist_ok=True)
        
        template_path = template['dir'] / template['file']
        with open(template_path, 'w') as f:
            f.write(template['content'])
    
    print("Created missing HTML templates")

def create_startup_script():
    """Create startup script"""
    
    startup_content = """#!/usr/bin/env python3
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
    
    print("\\nApplications:")
    print("Traditional WhatsApp: http://localhost:3000")
    print("Quantum WhatsApp: http://localhost:3001")
    print("Penetration Platform: http://localhost:4000")
    print("Enterprise WhatsApp: http://localhost:4000")
    print("Quantum Enterprise: http://localhost:5000")
    print("Advanced Pentest: http://localhost:6000")
    print("Quantum Blockchain: http://localhost:7000")
    
    print("\\nPress Ctrl+C to stop all services")
    
    try:
        time.sleep(3)
        webbrowser.open('http://localhost:3000')
        
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\\nStopping all services...")
        for process, name in processes:
            try:
                process.terminate()
                print(f"Stopped {name}")
            except:
                pass

if __name__ == "__main__":
    main()
"""
    
    with open(project_root / "start_all.py", 'w') as f:
        f.write(startup_content)
    
    print("Created startup script")

def create_requirements():
    """Create comprehensive requirements file"""
    
    requirements = """# Core dependencies
flask>=2.0.0
flask-socketio>=5.0.0
numpy>=1.21.0
cryptography>=3.4.8
qiskit>=0.39.0
matplotlib>=3.5.0
scipy>=1.7.0
pycryptodome>=3.15.0

# Web and networking
requests>=2.25.0
websockets>=10.0
jwt>=1.3.1
bcrypt>=3.2.0

# Database
sqlite3

# Optional advanced features
# redis>=4.0.0
# python-nmap>=0.7.1
# scapy>=2.4.5

# Security and encryption
hashlib
base64
uuid
json
time
datetime
threading
asyncio
os
sys
pathlib
"""
    
    with open(project_root / "requirements_complete.txt", 'w') as f:
        f.write(requirements)
    
    print("Created complete requirements file")

def main():
    """Run all fixes"""
    print("Fixing all code issues...")
    
    try:
        fix_quantum_whatsapp()
        fix_enterprise_whatsapp()
        fix_quantum_enterprise()
        fix_advanced_pentest()
        fix_quantum_blockchain()
        create_missing_templates()
        create_startup_script()
        create_requirements()
        
        print("\nSUCCESS: All fixes applied!")
        print("\nTo run the system:")
        print("1. pip install -r requirements_complete.txt")
        print("2. python start_all.py")
        
    except Exception as e:
        print(f"\nERROR: {e}")

if __name__ == "__main__":
    main()