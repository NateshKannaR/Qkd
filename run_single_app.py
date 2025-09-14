#!/usr/bin/env python3
"""
Run single application for testing
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def run_traditional_whatsapp():
    """Run traditional WhatsApp application"""
    print("Starting Traditional WhatsApp on http://localhost:3000")
    
    # Change to app directory
    app_dir = project_root / "websites" / "traditional_whatsapp"
    os.chdir(app_dir)
    
    # Import and run the app
    from app import app, socketio
    
    print("Server starting...")
    socketio.run(app, host='127.0.0.1', port=3000, debug=False)

if __name__ == "__main__":
    run_traditional_whatsapp()