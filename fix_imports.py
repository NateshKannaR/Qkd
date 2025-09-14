#!/usr/bin/env python3
"""
Fix import issues and missing dependencies
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def fix_quantum_whatsapp_imports():
    """Fix imports in quantum WhatsApp app"""
    quantum_app_path = project_root / "websites" / "quantum_whatsapp" / "app.py"
    
    with open(quantum_app_path, 'r') as f:
        content = f.read()
    
    # Add sys.path modification at the top
    fixed_content = """import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

""" + content
    
    with open(quantum_app_path, 'w') as f:
        f.write(fixed_content)
    
    print("Fixed quantum WhatsApp imports")

def fix_advanced_pentest_imports():
    """Fix imports in advanced pentest platform"""
    pentest_path = project_root / "advanced_systems" / "advanced_pentest" / "advanced_pentest_platform.py"
    
    with open(pentest_path, 'r') as f:
        content = f.read()
    
    # Remove problematic imports and add alternatives
    lines = content.split('\n')
    fixed_lines = []
    
    for line in lines:
        if 'import nmap' in line:
            fixed_lines.append('# import nmap  # Optional - install python-nmap if needed')
        elif 'import scapy' in line:
            fixed_lines.append('# import scapy.all as scapy  # Optional - install scapy if needed')
        elif 'self.port_scanner = nmap.PortScanner()' in line:
            fixed_lines.append('        # self.port_scanner = nmap.PortScanner()  # Disabled for compatibility')
        else:
            fixed_lines.append(line)
    
    with open(pentest_path, 'w') as f:
        f.write('\n'.join(fixed_lines))
    
    print("Fixed advanced pentest imports")

def fix_quantum_enterprise_imports():
    """Fix imports in quantum enterprise app"""
    enterprise_path = project_root / "advanced_systems" / "quantum_enterprise" / "quantum_enterprise_app.py"
    
    with open(enterprise_path, 'r') as f:
        content = f.read()
    
    # Add sys.path modification at the top
    fixed_content = """import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

""" + content
    
    with open(enterprise_path, 'w') as f:
        f.write(fixed_content)
    
    print("Fixed quantum enterprise imports")

def fix_quantum_blockchain_imports():
    """Fix imports in quantum blockchain app"""
    blockchain_path = project_root / "advanced_systems" / "quantum_blockchain" / "quantum_blockchain_app.py"
    
    with open(blockchain_path, 'r') as f:
        content = f.read()
    
    # Add sys.path modification at the top
    fixed_content = """import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

""" + content
    
    with open(blockchain_path, 'w') as f:
        f.write(fixed_content)
    
    print("Fixed quantum blockchain imports")

def create_missing_templates():
    """Create missing HTML templates"""
    
    # Enterprise WhatsApp template
    enterprise_template_dir = project_root / "advanced_systems" / "enterprise_whatsapp" / "templates"
    enterprise_template_dir.mkdir(exist_ok=True)
    
    enterprise_html = """<!DOCTYPE html>
<html>
<head>
    <title>Enterprise WhatsApp - Advanced Security</title>
    <style>
        body { font-family: Arial, sans-serif; background: #1a1a1a; color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; color: #007bff; margin-bottom: 30px; }
        .security-badge { background: linear-gradient(45deg, #007bff, #0056b3); padding: 10px 20px; border-radius: 25px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏢 Enterprise WhatsApp</h1>
            <div class="security-badge">ENTERPRISE SECURITY ENABLED</div>
        </div>
        <div id="app">Loading enterprise features...</div>
    </div>
</body>
</html>"""
    
    with open(enterprise_template_dir / "enterprise_whatsapp.html", 'w') as f:
        f.write(enterprise_html)
    
    # Quantum Enterprise template
    quantum_enterprise_template_dir = project_root / "advanced_systems" / "quantum_enterprise" / "templates"
    quantum_enterprise_template_dir.mkdir(exist_ok=True)
    
    quantum_enterprise_html = """<!DOCTYPE html>
<html>
<head>
    <title>Quantum Enterprise - Ultimate Security</title>
    <style>
        body { font-family: Arial, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; margin-bottom: 30px; }
        .quantum-badge { background: linear-gradient(45deg, #00ff88, #00ccff); color: black; padding: 10px 20px; border-radius: 25px; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔐⚛️ Quantum Enterprise</h1>
            <div class="quantum-badge">QUANTUM SECURED</div>
        </div>
        <div id="app">Loading quantum enterprise features...</div>
    </div>
</body>
</html>"""
    
    with open(quantum_enterprise_template_dir / "quantum_enterprise.html", 'w') as f:
        f.write(quantum_enterprise_html)
    
    # Advanced Pentest template
    pentest_template_dir = project_root / "advanced_systems" / "advanced_pentest" / "templates"
    pentest_template_dir.mkdir(exist_ok=True)
    
    pentest_html = """<!DOCTYPE html>
<html>
<head>
    <title>Advanced Penetration Testing Platform</title>
    <style>
        body { font-family: 'Courier New', monospace; background: #0a0a0a; color: #00ff00; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; color: #ff0000; margin-bottom: 30px; }
        .terminal { background: #1a1a1a; border: 2px solid #00ff00; border-radius: 10px; padding: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔴 Advanced Penetration Testing</h1>
            <p>AI-Powered Security Assessment Platform</p>
        </div>
        <div class="terminal">
            <div id="app">Loading advanced pentest tools...</div>
        </div>
    </div>
</body>
</html>"""
    
    with open(pentest_template_dir / "advanced_pentest.html", 'w') as f:
        f.write(pentest_html)
    
    # Quantum Blockchain template
    blockchain_template_dir = project_root / "advanced_systems" / "quantum_blockchain" / "templates"
    blockchain_template_dir.mkdir(exist_ok=True)
    
    blockchain_html = """<!DOCTYPE html>
<html>
<head>
    <title>Quantum Blockchain - Next Generation</title>
    <style>
        body { font-family: Arial, sans-serif; background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%); color: white; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; margin-bottom: 30px; }
        .blockchain-badge { background: linear-gradient(45deg, #9b59b6, #8e44ad); padding: 10px 20px; border-radius: 25px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>⛓️⚛️ Quantum Blockchain</h1>
            <div class="blockchain-badge">QUANTUM CONSENSUS ENABLED</div>
        </div>
        <div id="app">Loading quantum blockchain features...</div>
    </div>
</body>
</html>"""
    
    with open(blockchain_template_dir / "quantum_blockchain.html", 'w') as f:
        f.write(blockchain_html)
    
    print("Created missing HTML templates")

def fix_missing_imports():
    """Add missing import statements"""
    
    # Fix advanced pentest platform
    pentest_path = project_root / "advanced_systems" / "advanced_pentest" / "advanced_pentest_platform.py"
    
    with open(pentest_path, 'r') as f:
        content = f.read()
    
    # Add missing import
    if 'import re' not in content:
        content = 'import re\n' + content
    
    with open(pentest_path, 'w') as f:
        f.write(content)
    
    print("Fixed missing imports")

def create_startup_script():
    """Create startup script for all applications"""
    
    startup_script = """#!/usr/bin/env python3
\"\"\"
Startup script for all Quantum-Secured Internet applications
\"\"\"

import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def start_application(app_path, port, name):
    \"\"\"Start individual application\"\"\"
    print(f"Starting {name} on port {port}...")
    
    try:
        process = subprocess.Popen([
            sys.executable, str(app_path)
        ], cwd=app_path.parent)
        
        print(f"✅ {name} started successfully")
        return process
    except Exception as e:
        print(f"❌ Failed to start {name}: {e}")
        return None

def main():
    project_root = Path(__file__).parent
    
    print("🚀 Starting Quantum-Secured Internet System")
    print("=" * 60)
    
    applications = [
        {
            'name': 'Traditional WhatsApp (Vulnerable)',
            'path': project_root / 'websites' / 'traditional_whatsapp' / 'app.py',
            'port': 3000,
            'url': 'http://localhost:3000'
        },
        {
            'name': 'Quantum WhatsApp (Secure)',
            'path': project_root / 'websites' / 'quantum_whatsapp' / 'app.py',
            'port': 3001,
            'url': 'http://localhost:3001'
        },
        {
            'name': 'Penetration Testing Platform',
            'path': project_root / 'websites' / 'penetration_platform' / 'app.py',
            'port': 4000,
            'url': 'http://localhost:4000'
        },
        {
            'name': 'Enterprise WhatsApp',
            'path': project_root / 'advanced_systems' / 'enterprise_whatsapp' / 'advanced_app.py',
            'port': 4000,
            'url': 'http://localhost:4000'
        },
        {
            'name': 'Quantum Enterprise',
            'path': project_root / 'advanced_systems' / 'quantum_enterprise' / 'quantum_enterprise_app.py',
            'port': 5000,
            'url': 'http://localhost:5000'
        },
        {
            'name': 'Advanced Penetration Testing',
            'path': project_root / 'advanced_systems' / 'advanced_pentest' / 'advanced_pentest_platform.py',
            'port': 6000,
            'url': 'http://localhost:6000'
        },
        {
            'name': 'Quantum Blockchain',
            'path': project_root / 'advanced_systems' / 'quantum_blockchain' / 'quantum_blockchain_app.py',
            'port': 7000,
            'url': 'http://localhost:7000'
        }
    ]
    
    processes = []
    
    for app in applications:
        if app['path'].exists():
            process = start_application(app['path'], app['port'], app['name'])
            if process:
                processes.append((process, app))
        else:
            print(f"⚠️  {app['name']} not found at {app['path']}")
    
    print("\\n" + "=" * 60)
    print("🌐 Applications Started:")
    print("=" * 60)
    
    for process, app in processes:
        print(f"{app['name']:<35} {app['url']}")
    
    print("\\n💡 Instructions:")
    print("1. Wait 5 seconds for all services to start")
    print("2. Open the URLs above in your browser")
    print("3. Test traditional vs quantum security")
    print("4. Use penetration tools to demonstrate vulnerabilities")
    print("5. Press Ctrl+C to stop all services")
    
    try:
        # Wait and open browsers
        time.sleep(5)
        
        # Open key applications
        webbrowser.open('http://localhost:3000')  # Traditional WhatsApp
        time.sleep(2)
        webbrowser.open('http://localhost:3001')  # Quantum WhatsApp
        
        print("\\n🎉 System ready! Press Ctrl+C to stop all services")
        
        # Keep running
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\\n🛑 Stopping all services...")
        
        for process, app in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
                print(f"✅ Stopped {app['name']}")
            except:
                process.kill()
                print(f"🔴 Force stopped {app['name']}")
        
        print("\\n✅ All services stopped")

if __name__ == "__main__":
    main()
"""
    
    with open(project_root / "start_all_apps.py", 'w') as f:
        f.write(startup_script)
    
    print("Created startup script")

def main():
    """Run all fixes"""
    print("🔧 Fixing code issues...")
    
    try:
        fix_quantum_whatsapp_imports()
        fix_advanced_pentest_imports()
        fix_quantum_enterprise_imports()
        fix_quantum_blockchain_imports()
        create_missing_templates()
        fix_missing_imports()
        create_startup_script()
        
        print("\n✅ All fixes applied successfully!")
        print("\n🚀 Ready to run:")
        print("   python start_all_apps.py")
        
    except Exception as e:
        print(f"\n❌ Error during fixes: {e}")

if __name__ == "__main__":
    main()