import numpy as np
from typing import Tuple, List, Dict
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import secrets

class QuantumKeyDistribution:
    """BB84 Protocol Implementation for Quantum Key Distribution"""
    
    def __init__(self, key_length: int = 256):
        self.key_length = key_length
        self.photon_loss_rate = 0.1
        self.error_threshold = 0.11
        
    def generate_quantum_bits(self, n_bits: int) -> Tuple[np.ndarray, np.ndarray]:
        """Generate random bits and bases for Alice"""
        bits = np.random.randint(0, 2, n_bits)
        bases = np.random.randint(0, 2, n_bits)  # 0: rectilinear, 1: diagonal
        return bits, bases
    
    def encode_photons(self, bits: np.ndarray, bases: np.ndarray) -> np.ndarray:
        """Encode bits into photon polarizations"""
        photons = np.zeros(len(bits), dtype=complex)
        for i, (bit, base) in enumerate(zip(bits, bases)):
            if base == 0:  # Rectilinear basis
                photons[i] = 1 if bit == 0 else 1j  # |0⟩ or |1⟩
            else:  # Diagonal basis
                photons[i] = (1 + 1j)/np.sqrt(2) if bit == 0 else (1 - 1j)/np.sqrt(2)
        return photons
    
    def quantum_channel_transmission(self, photons: np.ndarray) -> np.ndarray:
        """Simulate quantum channel with photon loss"""
        mask = np.random.random(len(photons)) > self.photon_loss_rate
        return photons * mask
    
    def measure_photons(self, photons: np.ndarray, bases: np.ndarray) -> np.ndarray:
        """Bob measures photons using random bases"""
        measurements = np.zeros(len(photons))
        for i, (photon, base) in enumerate(zip(photons, bases)):
            if abs(photon) == 0:  # Lost photon
                measurements[i] = -1
                continue
                
            if base == 0:  # Rectilinear measurement
                prob_0 = abs(photon.real)**2
            else:  # Diagonal measurement
                rotated = (photon.real + photon.imag) / np.sqrt(2)
                prob_0 = abs(rotated)**2
                
            measurements[i] = 0 if np.random.random() < prob_0 else 1
        return measurements
    
    def sift_keys(self, alice_bits: np.ndarray, alice_bases: np.ndarray, 
                  bob_measurements: np.ndarray, bob_bases: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Sift matching bases and valid measurements"""
        valid_indices = (alice_bases == bob_bases) & (bob_measurements != -1)
        sifted_alice = alice_bits[valid_indices]
        sifted_bob = bob_measurements[valid_indices].astype(int)
        return sifted_alice, sifted_bob
    
    def error_correction(self, alice_key: np.ndarray, bob_key: np.ndarray) -> Tuple[np.ndarray, float]:
        """Cascade error correction protocol"""
        if len(alice_key) == 0:
            return np.array([]), 1.0
            
        errors = np.sum(alice_key != bob_key)
        error_rate = errors / len(alice_key)
        
        if error_rate > self.error_threshold:
            raise SecurityError(f"Error rate {error_rate:.3f} exceeds threshold")
        
        # Simplified error correction - in practice use Cascade protocol
        corrected_key = alice_key.copy()
        return corrected_key, error_rate
    
    def privacy_amplification(self, key: np.ndarray, error_rate: float) -> np.ndarray:
        """Privacy amplification using universal hashing"""
        if len(key) == 0:
            return np.array([])
            
        # Calculate secure key length based on error rate
        secure_length = max(1, int(len(key) * (1 - 2 * error_rate)))
        secure_length = min(secure_length, self.key_length // 8)
        
        # Use cryptographic hash for privacy amplification
        key_bytes = np.packbits(key)
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=secure_length,
            salt=b'quantum_salt',
            iterations=100000,
        )
        secure_key = kdf.derive(key_bytes.tobytes())
        return np.unpackbits(np.frombuffer(secure_key, dtype=np.uint8))[:self.key_length]

class SecurityError(Exception):
    pass