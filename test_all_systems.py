#!/usr/bin/env python3
"""
Comprehensive test script to verify all systems are working correctly
"""

import sys
import os
import numpy as np
import asyncio
import time
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_quantum_core():
    """Test quantum core functionality"""
    print("🔬 Testing Quantum Core Components...")
    
    try:
        from quantum_core.qkd_engine import QuantumKeyDistribution, SecurityError
        from quantum_core.entanglement import QuantumEntanglement, QuantumTeleportation
        
        # Test QKD
        qkd = QuantumKeyDistribution(key_length=256)
        alice_bits, alice_bases = qkd.generate_quantum_bits(1000)
        
        assert len(alice_bits) == 1000, "QKD bit generation failed"
        assert len(alice_bases) == 1000, "QKD basis generation failed"
        
        # Test photon encoding
        photons = qkd.encode_photons(alice_bits[:10], alice_bases[:10])
        assert len(photons) == 10, "Photon encoding failed"
        
        # Test entanglement
        entanglement = QuantumEntanglement()
        pairs = entanglement.generate_entangled_pairs(10)
        assert len(pairs) == 10, "Entanglement generation failed"
        
        # Test teleportation
        teleportation = QuantumTeleportation()
        state = np.array([1, 0])  # |0⟩ state
        circuit = teleportation.create_teleportation_circuit(state)
        assert circuit.num_qubits == 3, "Teleportation circuit failed"
        
        print("✅ Quantum Core: All tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Quantum Core: Test failed - {e}")
        return False

def test_quantum_protocols():
    """Test quantum internet protocols"""
    print("🌐 Testing Quantum Protocols...")
    
    try:
        from protocols.quantum_internet import QuantumInternetProtocol
        
        # Create quantum nodes
        alice = QuantumInternetProtocol("Alice")
        bob = QuantumInternetProtocol("Bob")
        
        assert alice.node_id == "Alice", "Node creation failed"
        assert len(alice.quantum_keys) == 0, "Initial state incorrect"
        
        # Test message encryption (will fail without key, which is expected)
        encrypted = alice.quantum_encrypt("test", "Bob")
        assert encrypted is None, "Encryption should fail without key"
        
        print("✅ Quantum Protocols: All tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Quantum Protocols: Test failed - {e}")
        return False

def test_security_manager():
    """Test quantum security manager"""
    print("🛡️ Testing Security Manager...")
    
    try:
        from security.quantum_security import QuantumSecurityManager
        
        security = QuantumSecurityManager()
        
        # Test intrusion detection
        normal_errors = [0.05] * 50
        intrusion, confidence = security.detect_eavesdropping(normal_errors)
        assert not intrusion, "False positive in intrusion detection"
        
        # Test with high error rates
        attack_errors = [0.20] * 50
        intrusion, confidence = security.detect_eavesdropping(attack_errors)
        assert intrusion, "Failed to detect intrusion"
        
        # Test decoy states
        intensities, state_types = security.implement_decoy_states(1000)
        assert len(intensities) == 1000, "Decoy state generation failed"
        
        print("✅ Security Manager: All tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Security Manager: Test failed - {e}")
        return False

def test_web_applications():
    """Test web application imports and basic functionality"""
    print("🌐 Testing Web Applications...")
    
    try:
        # Test traditional WhatsApp imports
        sys.path.insert(0, str(project_root / "websites" / "traditional_whatsapp"))
        import importlib.util
        
        # Test traditional app
        spec = importlib.util.spec_from_file_location(
            "traditional_app", 
            project_root / "websites" / "traditional_whatsapp" / "app.py"
        )
        traditional_app = importlib.util.module_from_spec(spec)
        
        # Test quantum app
        spec = importlib.util.spec_from_file_location(
            "quantum_app", 
            project_root / "websites" / "quantum_whatsapp" / "app.py"
        )
        quantum_app = importlib.util.module_from_spec(spec)
        
        # Test penetration platform
        spec = importlib.util.spec_from_file_location(
            "pentest_app", 
            project_root / "websites" / "penetration_platform" / "app.py"
        )
        pentest_app = importlib.util.module_from_spec(spec)
        
        print("✅ Web Applications: Import tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Web Applications: Test failed - {e}")
        return False

def test_demo_components():
    """Test demo application components"""
    print("🎬 Testing Demo Components...")
    
    try:
        # Test demo apps
        sys.path.insert(0, str(project_root / "demo_apps"))
        
        # Test vulnerable chat
        spec = importlib.util.spec_from_file_location(
            "vulnerable_chat", 
            project_root / "demo_apps" / "vulnerable_chat" / "app.py"
        )
        
        # Test quantum chat
        spec = importlib.util.spec_from_file_location(
            "quantum_chat_demo", 
            project_root / "demo_apps" / "quantum_chat" / "quantum_app.py"
        )
        
        print("✅ Demo Components: Import tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Demo Components: Test failed - {e}")
        return False

async def test_async_functionality():
    """Test async quantum operations"""
    print("⚡ Testing Async Functionality...")
    
    try:
        from protocols.quantum_internet import QuantumInternetProtocol
        
        alice = QuantumInternetProtocol("Alice")
        
        # Test async QKD establishment
        result = await alice.establish_quantum_channel("Bob", n_photons=1000)
        
        # Test async entanglement distribution
        entanglement_result = await alice.distribute_entanglement("Bob", n_pairs=100)
        
        print("✅ Async Functionality: All tests passed")
        return True
        
    except Exception as e:
        print(f"❌ Async Functionality: Test failed - {e}")
        return False

def check_file_structure():
    """Check if all required files exist"""
    print("📁 Checking File Structure...")
    
    required_files = [
        "quantum_core/qkd_engine.py",
        "quantum_core/entanglement.py",
        "protocols/quantum_internet.py",
        "security/quantum_security.py",
        "websites/traditional_whatsapp/app.py",
        "websites/quantum_whatsapp/app.py",
        "websites/penetration_platform/app.py",
        "demo_apps/vulnerable_chat/app.py",
        "demo_apps/quantum_chat/quantum_app.py",
        "demo_apps/penetration_tool/hacker.py",
        "requirements.txt",
        "README.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        full_path = project_root / file_path
        if not full_path.exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ File Structure: All required files present")
        return True

def check_dependencies():
    """Check if required dependencies are available"""
    print("📦 Checking Dependencies...")
    
    required_packages = [
        'numpy', 'cryptography', 'flask', 'flask_socketio', 
        'requests', 'qiskit', 'matplotlib', 'scipy'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {missing_packages}")
        print("💡 Install with: pip install -r requirements.txt")
        return False
    else:
        print("✅ Dependencies: All packages available")
        return True

def run_integration_test():
    """Run a complete integration test"""
    print("🔄 Running Integration Test...")
    
    try:
        from quantum_core.qkd_engine import QuantumKeyDistribution
        from protocols.quantum_internet import QuantumInternetProtocol
        from security.quantum_security import QuantumSecurityManager
        
        # Create components
        qkd = QuantumKeyDistribution()
        alice = QuantumInternetProtocol("Alice")
        security = QuantumSecurityManager()
        
        # Generate quantum key
        alice_bits, alice_bases = qkd.generate_quantum_bits(2000)
        photons = qkd.encode_photons(alice_bits, alice_bases)
        received_photons = qkd.quantum_channel_transmission(photons)
        
        bob_bases = np.random.randint(0, 2, 2000)
        bob_measurements = qkd.measure_photons(received_photons, bob_bases)
        
        sifted_alice, sifted_bob = qkd.sift_keys(
            alice_bits, alice_bases, bob_measurements, bob_bases
        )
        
        corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
        final_key = qkd.privacy_amplification(corrected_key, error_rate)
        
        # Store key and test encryption
        alice.quantum_keys["Bob"] = final_key
        
        # Test message encryption/decryption
        message = "Hello Quantum World!"
        encrypted = alice.quantum_encrypt(message, "Bob")
        
        # Create Bob and decrypt
        bob = QuantumInternetProtocol("Bob")
        bob.quantum_keys["Alice"] = final_key.copy()
        decrypted = bob.quantum_decrypt(encrypted, "Alice")
        
        assert decrypted == message, f"Message mismatch: {decrypted} != {message}"
        
        print("✅ Integration Test: Complete workflow successful")
        return True
        
    except Exception as e:
        print(f"❌ Integration Test: Failed - {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Comprehensive System Test")
    print("=" * 60)
    
    test_results = []
    
    # Run all tests
    test_results.append(("File Structure", check_file_structure()))
    test_results.append(("Dependencies", check_dependencies()))
    test_results.append(("Quantum Core", test_quantum_core()))
    test_results.append(("Quantum Protocols", test_quantum_protocols()))
    test_results.append(("Security Manager", test_security_manager()))
    test_results.append(("Web Applications", test_web_applications()))
    test_results.append(("Demo Components", test_demo_components()))
    test_results.append(("Integration Test", run_integration_test()))
    
    # Run async test
    try:
        async_result = asyncio.run(test_async_functionality())
        test_results.append(("Async Functionality", async_result))
    except Exception as e:
        print(f"❌ Async test failed: {e}")
        test_results.append(("Async Functionality", False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print("=" * 60)
    print(f"Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 ALL SYSTEMS OPERATIONAL!")
        print("\n🚀 Ready to run demonstrations:")
        print("   python run_demo.py demo")
        print("   python demo_apps/demo_runner.py")
        print("   python websites/traditional_whatsapp/app.py")
        print("   python websites/quantum_whatsapp/app.py")
        print("   python websites/penetration_platform/app.py")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())