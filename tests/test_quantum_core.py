import unittest
import numpy as np
from quantum_core.qkd_engine import QuantumKeyDistribution, SecurityError
from quantum_core.entanglement import QuantumEntanglement, QuantumTeleportation

class TestQuantumKeyDistribution(unittest.TestCase):
    
    def setUp(self):
        self.qkd = QuantumKeyDistribution(key_length=256)
    
    def test_generate_quantum_bits(self):
        bits, bases = self.qkd.generate_quantum_bits(1000)
        self.assertEqual(len(bits), 1000)
        self.assertEqual(len(bases), 1000)
        self.assertTrue(np.all((bits == 0) | (bits == 1)))
        self.assertTrue(np.all((bases == 0) | (bases == 1)))
    
    def test_encode_photons(self):
        bits = np.array([0, 1, 0, 1])
        bases = np.array([0, 0, 1, 1])
        photons = self.qkd.encode_photons(bits, bases)
        self.assertEqual(len(photons), 4)
        self.assertTrue(np.all(np.abs(photons) > 0))
    
    def test_sift_keys(self):
        alice_bits = np.array([0, 1, 0, 1, 1])
        alice_bases = np.array([0, 0, 1, 1, 0])
        bob_measurements = np.array([0, 1, 1, 1, 1])
        bob_bases = np.array([0, 0, 1, 0, 0])
        
        sifted_alice, sifted_bob = self.qkd.sift_keys(
            alice_bits, alice_bases, bob_measurements, bob_bases
        )
        
        # Should match where bases are the same
        expected_length = 3  # positions 0, 1, 4
        self.assertEqual(len(sifted_alice), expected_length)
        self.assertEqual(len(sifted_bob), expected_length)
    
    def test_error_correction_low_error(self):
        # Test with low error rate
        alice_key = np.array([0, 1, 0, 1, 1, 0] * 10)
        bob_key = alice_key.copy()
        bob_key[0] = 1 - bob_key[0]  # Introduce single error
        
        corrected_key, error_rate = self.qkd.error_correction(alice_key, bob_key)
        self.assertLess(error_rate, 0.11)
        self.assertEqual(len(corrected_key), len(alice_key))
    
    def test_error_correction_high_error(self):
        # Test with high error rate (should fail)
        alice_key = np.array([0, 1, 0, 1])
        bob_key = np.array([1, 0, 1, 0])  # All bits different
        
        with self.assertRaises(SecurityError):
            self.qkd.error_correction(alice_key, bob_key)
    
    def test_privacy_amplification(self):
        key = np.random.randint(0, 2, 1000)
        error_rate = 0.05
        
        secure_key = self.qkd.privacy_amplification(key, error_rate)
        self.assertLessEqual(len(secure_key), len(key))
        self.assertEqual(len(secure_key), self.qkd.key_length)

class TestQuantumEntanglement(unittest.TestCase):
    
    def setUp(self):
        self.entanglement = QuantumEntanglement()
    
    def test_create_bell_pair(self):
        circuit = self.entanglement.create_bell_pair()
        self.assertEqual(circuit.num_qubits, 2)
        self.assertEqual(circuit.num_clbits, 2)
    
    def test_generate_entangled_pairs(self):
        pairs = self.entanglement.generate_entangled_pairs(10)
        self.assertEqual(len(pairs), 10)
        for pair in pairs:
            self.assertEqual(pair.num_qubits, 2)
    
    def test_verify_entanglement(self):
        # Test with perfect correlations (should indicate entanglement)
        perfect_measurements = [(0, 0), (1, 1)] * 50
        violation = self.entanglement.verify_entanglement(perfect_measurements)
        self.assertGreater(violation, 0.5)
        
        # Test with random measurements (should not indicate entanglement)
        random_measurements = [(np.random.randint(0, 2), np.random.randint(0, 2)) for _ in range(100)]
        violation = self.entanglement.verify_entanglement(random_measurements)
        self.assertLess(violation, 0.8)

class TestQuantumTeleportation(unittest.TestCase):
    
    def setUp(self):
        self.teleportation = QuantumTeleportation()
    
    def test_create_teleportation_circuit(self):
        state = np.array([1, 0])  # |0⟩ state
        circuit = self.teleportation.create_teleportation_circuit(state)
        self.assertEqual(circuit.num_qubits, 3)
        self.assertEqual(circuit.num_clbits, 3)
    
    def test_teleport_quantum_state(self):
        # Test teleportation of |0⟩ state
        state = np.array([1, 0])
        teleported_state, success = self.teleportation.teleport_quantum_state(state)
        
        self.assertIsInstance(success, bool)
        self.assertEqual(len(teleported_state), 2)
        
        if success:
            # Check if states are close (allowing for numerical errors)
            fidelity = abs(np.dot(np.conj(state), teleported_state))**2
            self.assertGreater(fidelity, 0.9)

if __name__ == '__main__':
    unittest.main()