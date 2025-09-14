#!/usr/bin/env python3
"""
Simple test script to verify core functionality
"""

import sys
import os
import numpy as np
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_quantum_core():
    """Test quantum core functionality"""
    print("Testing Quantum Core Components...")
    
    try:
        from quantum_core.qkd_engine import QuantumKeyDistribution
        from quantum_core.entanglement import QuantumEntanglement
        
        # Test QKD
        qkd = QuantumKeyDistribution(key_length=256)
        alice_bits, alice_bases = qkd.generate_quantum_bits(1000)
        
        print(f"  QKD bit generation: {len(alice_bits)} bits generated")
        
        # Test photon encoding
        photons = qkd.encode_photons(alice_bits[:10], alice_bases[:10])
        print(f"  Photon encoding: {len(photons)} photons encoded")
        
        # Test entanglement
        entanglement = QuantumEntanglement()
        pairs = entanglement.generate_entangled_pairs(10)
        print(f"  Entanglement: {len(pairs)} Bell pairs generated")
        
        print("PASS: Quantum Core tests successful")
        return True
        
    except Exception as e:
        print(f"FAIL: Quantum Core test failed - {e}")
        return False

def test_protocols():
    """Test quantum protocols"""
    print("Testing Quantum Protocols...")
    
    try:
        from protocols.quantum_internet import QuantumInternetProtocol
        
        alice = QuantumInternetProtocol("Alice")
        bob = QuantumInternetProtocol("Bob")
        
        print(f"  Created nodes: {alice.node_id}, {bob.node_id}")
        
        # Test status
        status = alice.get_network_status()
        print(f"  Network status: {status['node_id']} with {len(status['quantum_keys'])} keys")
        
        print("PASS: Quantum Protocols tests successful")
        return True
        
    except Exception as e:
        print(f"FAIL: Quantum Protocols test failed - {e}")
        return False

def test_security():
    """Test security manager"""
    print("Testing Security Manager...")
    
    try:
        from security.quantum_security import QuantumSecurityManager
        
        security = QuantumSecurityManager()
        
        # Test intrusion detection
        normal_errors = [0.05] * 50
        intrusion, confidence = security.detect_eavesdropping(normal_errors)
        print(f"  Intrusion detection (normal): {intrusion}, confidence: {confidence:.3f}")
        
        # Test with attack
        attack_errors = [0.20] * 50
        intrusion, confidence = security.detect_eavesdropping(attack_errors)
        print(f"  Intrusion detection (attack): {intrusion}, confidence: {confidence:.3f}")
        
        print("PASS: Security Manager tests successful")
        return True
        
    except Exception as e:
        print(f"FAIL: Security Manager test failed - {e}")
        return False

def test_integration():
    """Test complete workflow"""
    print("Testing Integration Workflow...")
    
    try:
        from quantum_core.qkd_engine import QuantumKeyDistribution
        from protocols.quantum_internet import QuantumInternetProtocol
        
        # Create QKD system
        qkd = QuantumKeyDistribution()
        alice = QuantumInternetProtocol("Alice")
        bob = QuantumInternetProtocol("Bob")
        
        # Generate quantum key
        alice_bits, alice_bases = qkd.generate_quantum_bits(2000)
        photons = qkd.encode_photons(alice_bits, alice_bases)
        received_photons = qkd.quantum_channel_transmission(photons)
        
        bob_bases = np.random.randint(0, 2, 2000)
        bob_measurements = qkd.measure_photons(received_photons, bob_bases)
        
        sifted_alice, sifted_bob = qkd.sift_keys(
            alice_bits, alice_bases, bob_measurements, bob_bases
        )
        
        print(f"  Sifted key length: {len(sifted_alice)} bits")
        
        corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
        final_key = qkd.privacy_amplification(corrected_key, error_rate)
        
        print(f"  Final key length: {len(final_key)} bits, error rate: {error_rate:.3f}")
        
        # Test encryption/decryption
        alice.quantum_keys["Bob"] = final_key.copy()
        bob.quantum_keys["Alice"] = final_key.copy()
        
        message = "Hello Quantum World!"
        encrypted = alice.quantum_encrypt(message, "Bob")
        decrypted = bob.quantum_decrypt(encrypted, "Alice")
        
        print(f"  Message test: '{message}' -> encrypted -> '{decrypted}'")
        
        if decrypted == message:
            print("PASS: Integration test successful")
            return True
        else:
            print("FAIL: Message mismatch in integration test")
            return False
        
    except Exception as e:
        print(f"FAIL: Integration test failed - {e}")
        return False

def check_files():
    """Check if key files exist"""
    print("Checking File Structure...")
    
    key_files = [
        "quantum_core/qkd_engine.py",
        "quantum_core/entanglement.py",
        "protocols/quantum_internet.py",
        "security/quantum_security.py",
        "websites/traditional_whatsapp/app.py",
        "websites/quantum_whatsapp/app.py",
        "websites/penetration_platform/app.py"
    ]
    
    missing = []
    for file_path in key_files:
        if not (project_root / file_path).exists():
            missing.append(file_path)
    
    if missing:
        print(f"FAIL: Missing files: {missing}")
        return False
    else:
        print("PASS: All key files present")
        return True

def main():
    """Run all tests"""
    print("=" * 50)
    print("QUANTUM-SECURED INTERNET SYSTEM TEST")
    print("=" * 50)
    
    tests = [
        ("File Structure", check_files),
        ("Quantum Core", test_quantum_core),
        ("Quantum Protocols", test_protocols),
        ("Security Manager", test_security),
        ("Integration Workflow", test_integration)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n[{test_name}]")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print("=" * 50)
    print(f"Results: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\nSUCCESS: All systems operational!")
        print("\nReady to run:")
        print("  Traditional WhatsApp: python websites/traditional_whatsapp/app.py")
        print("  Quantum WhatsApp: python websites/quantum_whatsapp/app.py") 
        print("  Penetration Platform: python websites/penetration_platform/app.py")
        print("  Demo: python demo_apps/demo_runner.py")
    else:
        print("\nWARNING: Some tests failed")
    
    return 0 if passed == len(results) else 1

if __name__ == "__main__":
    exit(main())