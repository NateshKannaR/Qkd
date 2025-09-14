#!/usr/bin/env python3
"""
Quick start script for Quantum-Secured Internet Prototype
"""

import sys
import asyncio
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'numpy', 'cryptography', 'qiskit', 'flask', 
        'websockets', 'matplotlib', 'scipy'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install with: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies satisfied")
    return True

def run_demo():
    """Run the quantum demo"""
    print("🚀 Starting Quantum-Secured Internet Demo...")
    
    try:
        from examples.quantum_demo import QuantumDemo
        demo = QuantumDemo()
        asyncio.run(demo.run_full_demo())
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False
    
    return True

def run_tests():
    """Run the test suite"""
    print("🧪 Running quantum tests...")
    
    try:
        import unittest
        loader = unittest.TestLoader()
        suite = loader.discover('tests', pattern='test_*.py')
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        return result.wasSuccessful()
    except Exception as e:
        print(f"❌ Tests failed: {e}")
        return False

def start_network():
    """Start quantum network servers"""
    print("🌐 Starting quantum network...")
    print("Use Ctrl+C to stop servers")
    
    try:
        # Start multiple servers
        processes = []
        
        # Alice (port 8765)
        p1 = subprocess.Popen([
            sys.executable, 'network/quantum_server.py', 'alice', '8765'
        ])
        processes.append(p1)
        
        # Bob (port 8766)
        p2 = subprocess.Popen([
            sys.executable, 'network/quantum_server.py', 'bob', '8766'
        ])
        processes.append(p2)
        
        print("✅ Quantum servers started:")
        print("   - Alice: ws://localhost:8765")
        print("   - Bob: ws://localhost:8766")
        print("\n📱 Connect clients with:")
        print("   python network/quantum_client.py client1 localhost 8765")
        
        # Wait for processes
        for p in processes:
            p.wait()
            
    except KeyboardInterrupt:
        print("\n🛑 Stopping quantum network...")
        for p in processes:
            p.terminate()
    except Exception as e:
        print(f"❌ Network startup failed: {e}")

def show_help():
    """Show help information"""
    print("""
🔐⚛️ Quantum-Secured Internet Prototype

Usage: python run_demo.py [command]

Commands:
  demo      Run comprehensive quantum demo (default)
  test      Run test suite
  network   Start quantum network servers
  help      Show this help message

Examples:
  python run_demo.py demo      # Run full demonstration
  python run_demo.py test      # Run unit tests
  python run_demo.py network   # Start network servers

For more information, see README.md
""")

def main():
    """Main entry point"""
    # Change to project directory
    project_dir = Path(__file__).parent
    import os
    os.chdir(project_dir)
    
    # Add project to Python path
    sys.path.insert(0, str(project_dir))
    
    # Parse command line arguments
    command = sys.argv[1] if len(sys.argv) > 1 else 'demo'
    
    if command == 'help':
        show_help()
        return
    
    # Check dependencies first
    if not check_dependencies():
        print("\n💡 Tip: Install dependencies with:")
        print("   pip install -r requirements.txt")
        return
    
    # Execute command
    if command == 'demo':
        success = run_demo()
        if success:
            print("\n🎉 Demo completed successfully!")
        else:
            print("\n❌ Demo failed!")
            
    elif command == 'test':
        success = run_tests()
        if success:
            print("\n✅ All tests passed!")
        else:
            print("\n❌ Some tests failed!")
            
    elif command == 'network':
        start_network()
        
    else:
        print(f"❌ Unknown command: {command}")
        show_help()

if __name__ == "__main__":
    main()