#!/usr/bin/env python3
"""
Quantum vs Classical Security Demonstration Runner
Shows how traditional encryption can be hacked vs quantum security
"""

import subprocess
import time
import threading
import webbrowser
from colorama import init, Fore, Style
import sys
import os

init()

class SecurityDemo:
    """Orchestrates the complete security demonstration"""
    
    def __init__(self):
        self.processes = []
        
    def print_banner(self):
        print(f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════════════════════╗
║                    QUANTUM vs CLASSICAL SECURITY DEMO                       ║
║                                                                              ║
║  🔓 Vulnerable Chat App  →  🔐 Quantum-Secured Chat  →  🛡️ Unhackable      ║
╚══════════════════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}

{Fore.YELLOW}This demonstration shows:{Style.RESET_ALL}
1. {Fore.RED}How traditional encryption can be easily hacked{Style.RESET_ALL}
2. {Fore.GREEN}How quantum cryptography prevents all attacks{Style.RESET_ALL}
3. {Fore.CYAN}The quantum advantage in cybersecurity{Style.RESET_ALL}
""")
    
    def start_vulnerable_chat(self):
        """Start the vulnerable chat application"""
        print(f"{Fore.YELLOW}[*] Starting vulnerable chat application...{Style.RESET_ALL}")
        
        try:
            # Change to vulnerable chat directory
            vuln_dir = os.path.join(os.path.dirname(__file__), 'vulnerable_chat')
            
            process = subprocess.Popen([
                sys.executable, 'app.py'
            ], cwd=vuln_dir)
            
            self.processes.append(process)
            
            print(f"{Fore.GREEN}[+] Vulnerable chat started on http://localhost:5000{Style.RESET_ALL}")
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[-] Failed to start vulnerable chat: {e}{Style.RESET_ALL}")
            return False
    
    def start_quantum_chat(self):
        """Start the quantum-secured chat application"""
        print(f"{Fore.YELLOW}[*] Starting quantum-secured chat application...{Style.RESET_ALL}")
        
        try:
            # Change to quantum chat directory
            quantum_dir = os.path.join(os.path.dirname(__file__), 'quantum_chat')
            
            # Add parent directories to Python path
            env = os.environ.copy()
            parent_dir = os.path.dirname(os.path.dirname(__file__))
            env['PYTHONPATH'] = parent_dir + os.pathsep + env.get('PYTHONPATH', '')
            
            process = subprocess.Popen([
                sys.executable, 'quantum_app.py'
            ], cwd=quantum_dir, env=env)
            
            self.processes.append(process)
            
            print(f"{Fore.GREEN}[+] Quantum chat started on http://localhost:5001{Style.RESET_ALL}")
            return True
            
        except Exception as e:
            print(f"{Fore.RED}[-] Failed to start quantum chat: {e}{Style.RESET_ALL}")
            return False
    
    def run_penetration_test(self):
        """Run the penetration test against vulnerable chat"""
        print(f"\n{Fore.CYAN}[*] Running penetration test in 5 seconds...{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}[*] Make sure to send some messages in the vulnerable chat first!{Style.RESET_ALL}")
        
        time.sleep(5)
        
        try:
            pen_dir = os.path.join(os.path.dirname(__file__), 'penetration_tool')
            
            process = subprocess.Popen([
                sys.executable, 'hacker.py', '--mode', 'full'
            ], cwd=pen_dir)
            
            process.wait()  # Wait for penetration test to complete
            
        except Exception as e:
            print(f"{Fore.RED}[-] Penetration test failed: {e}{Style.RESET_ALL}")
    
    def open_browsers(self):
        """Open browsers to both applications"""
        print(f"{Fore.YELLOW}[*] Opening browsers...{Style.RESET_ALL}")
        
        time.sleep(3)  # Wait for servers to start
        
        try:
            webbrowser.open('http://localhost:5000')  # Vulnerable chat
            time.sleep(2)
            webbrowser.open('http://localhost:5001')  # Quantum chat
            
            print(f"{Fore.GREEN}[+] Browsers opened to both applications{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}[-] Failed to open browsers: {e}{Style.RESET_ALL}")
    
    def show_instructions(self):
        """Show demonstration instructions"""
        print(f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════════════════════╗
║                              DEMO INSTRUCTIONS                               ║
╚══════════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.YELLOW}STEP 1: Test Vulnerable Chat (http://localhost:5000){Style.RESET_ALL}
• Open the vulnerable chat application
• Join a chat room and send some messages
• Notice the exposed debug information
• Click "Show All Messages" to see how data is exposed

{Fore.RED}STEP 2: Watch the Hack in Action{Style.RESET_ALL}
• The penetration tool will automatically demonstrate:
  - Debug endpoint exploitation
  - Encryption key extraction
  - Message interception
  - Real-time monitoring
• See how easily traditional encryption is compromised

{Fore.GREEN}STEP 3: Experience Quantum Security (http://localhost:5001){Style.RESET_ALL}
• Open the quantum-secured chat application
• Establish quantum channel (QKD protocol)
• Send quantum-encrypted messages
• Try to hack it - it's impossible!
• Compare security features side-by-side

{Fore.CYAN}STEP 4: Understand the Quantum Advantage{Style.RESET_ALL}
• Click "Quantum vs Classical" comparison
• See why quantum cryptography is unhackable
• Understand information-theoretic security
• Learn about eavesdropping detection

{Fore.MAGENTA}Press Ctrl+C to stop all services when done{Style.RESET_ALL}
""")
    
    def run_demo(self):
        """Run the complete demonstration"""
        self.print_banner()
        
        # Start both applications
        if not self.start_vulnerable_chat():
            return
        
        if not self.start_quantum_chat():
            return
        
        # Open browsers
        browser_thread = threading.Thread(target=self.open_browsers)
        browser_thread.start()
        
        # Show instructions
        self.show_instructions()
        
        # Wait a bit then run penetration test
        pen_thread = threading.Thread(target=self.run_penetration_test)
        pen_thread.start()
        
        try:
            print(f"\n{Fore.GREEN}[+] Demo is running! Press Ctrl+C to stop all services{Style.RESET_ALL}")
            
            # Keep main thread alive
            while True:
                time.sleep(1)
                
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}[*] Stopping demo services...{Style.RESET_ALL}")
            self.cleanup()
    
    def cleanup(self):
        """Clean up all processes"""
        for process in self.processes:
            try:
                process.terminate()
                process.wait(timeout=5)
            except:
                process.kill()
        
        print(f"{Fore.GREEN}[+] All services stopped{Style.RESET_ALL}")

def main():
    """Main entry point"""
    demo = SecurityDemo()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'vulnerable':
            demo.start_vulnerable_chat()
            input("Press Enter to stop...")
        elif sys.argv[1] == 'quantum':
            demo.start_quantum_chat()
            input("Press Enter to stop...")
        elif sys.argv[1] == 'hack':
            demo.run_penetration_test()
        else:
            print("Usage: python demo_runner.py [vulnerable|quantum|hack]")
    else:
        demo.run_demo()

if __name__ == "__main__":
    main()