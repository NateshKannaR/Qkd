import numpy as np
import hashlib
import hmac
from typing import Dict, List, Tuple, Optional
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

class QuantumSecurityManager:
    """Advanced quantum security protocols and intrusion detection"""
    
    def __init__(self):
        self.intrusion_threshold = 0.15
        self.authentication_keys: Dict[str, bytes] = {}
        self.session_keys: Dict[str, bytes] = {}
        
    def quantum_authentication(self, message: bytes, quantum_key: np.ndarray, node_id: str) -> bytes:
        """Quantum-secured message authentication using Wegman-Carter"""
        # Convert quantum key to bytes
        key_bytes = np.packbits(quantum_key[:256])  # Use 256 bits for authentication
        
        # Generate authentication tag using HMAC
        auth_tag = hmac.new(key_bytes.tobytes(), message, hashlib.sha256).digest()
        
        # Store authentication key for verification
        self.authentication_keys[node_id] = key_bytes.tobytes()
        
        return auth_tag
    
    def verify_quantum_authentication(self, message: bytes, auth_tag: bytes, node_id: str) -> bool:
        """Verify quantum authentication tag"""
        if node_id not in self.authentication_keys:
            return False
        
        expected_tag = hmac.new(self.authentication_keys[node_id], message, hashlib.sha256).digest()
        return hmac.compare_digest(auth_tag, expected_tag)
    
    def detect_eavesdropping(self, error_rates: List[float], window_size: int = 100) -> Tuple[bool, float]:
        """Detect eavesdropping attempts using statistical analysis"""
        if len(error_rates) < window_size:
            return False, 0.0
        
        # Calculate moving average of error rates
        recent_errors = error_rates[-window_size:]
        avg_error_rate = np.mean(recent_errors)
        error_variance = np.var(recent_errors)
        
        # Detect anomalous error patterns
        intrusion_detected = (
            avg_error_rate > self.intrusion_threshold or
            error_variance > 0.01  # High variance indicates tampering
        )
        
        confidence = min(1.0, (avg_error_rate - 0.05) / 0.1) if intrusion_detected else 0.0
        
        return intrusion_detected, confidence
    
    def quantum_digital_signature(self, message: bytes, quantum_key: np.ndarray) -> Dict:
        """Create quantum digital signature using quantum one-way functions"""
        # Use quantum key as seed for signature generation
        key_hash = hashlib.sha256(np.packbits(quantum_key).tobytes()).digest()
        
        # Generate signature using quantum-resistant hash
        signature_data = {
            'message_hash': hashlib.sha256(message).hexdigest(),
            'quantum_signature': hashlib.sha256(message + key_hash).hexdigest(),
            'timestamp': int(np.random.random() * 1000000),  # Simulated timestamp
            'key_fingerprint': hashlib.sha256(key_hash).hexdigest()[:16]
        }
        
        return signature_data
    
    def verify_quantum_signature(self, message: bytes, signature: Dict, quantum_key: np.ndarray) -> bool:
        """Verify quantum digital signature"""
        # Recreate signature
        key_hash = hashlib.sha256(np.packbits(quantum_key).tobytes()).digest()
        expected_signature = hashlib.sha256(message + key_hash).hexdigest()
        
        # Verify message hash and signature
        message_hash_valid = signature['message_hash'] == hashlib.sha256(message).hexdigest()
        signature_valid = signature['quantum_signature'] == expected_signature
        
        return message_hash_valid and signature_valid
    
    def implement_decoy_states(self, n_photons: int, decoy_ratio: float = 0.2) -> Tuple[np.ndarray, np.ndarray]:
        """Implement decoy state protocol for enhanced security"""
        n_decoys = int(n_photons * decoy_ratio)
        n_signal = n_photons - n_decoys
        
        # Generate signal and decoy states
        signal_intensities = np.ones(n_signal)  # Full intensity
        decoy_intensities = np.random.uniform(0.1, 0.5, n_decoys)  # Reduced intensity
        
        # Combine and shuffle
        all_intensities = np.concatenate([signal_intensities, decoy_intensities])
        indices = np.random.permutation(n_photons)
        
        intensities = all_intensities[indices]
        state_types = np.concatenate([np.ones(n_signal), np.zeros(n_decoys)])[indices]
        
        return intensities, state_types
    
    def analyze_decoy_states(self, intensities: np.ndarray, state_types: np.ndarray, 
                           measurements: np.ndarray) -> Dict:
        """Analyze decoy state measurements for security"""
        signal_mask = state_types == 1
        decoy_mask = state_types == 0
        
        signal_count = np.sum(signal_mask & (measurements != -1))
        decoy_count = np.sum(decoy_mask & (measurements != -1))
        
        # Calculate gain and error rates
        signal_gain = signal_count / np.sum(signal_mask) if np.sum(signal_mask) > 0 else 0
        decoy_gain = decoy_count / np.sum(decoy_mask) if np.sum(decoy_mask) > 0 else 0
        
        # Security analysis
        security_parameter = abs(signal_gain - decoy_gain)
        secure = security_parameter < 0.1  # Threshold for security
        
        return {
            'signal_gain': signal_gain,
            'decoy_gain': decoy_gain,
            'security_parameter': security_parameter,
            'secure': secure
        }
    
    def post_quantum_encryption(self, data: bytes, key: bytes) -> bytes:
        """Post-quantum cryptographic encryption as backup"""
        # Use AES-256 as quantum-resistant symmetric encryption
        cipher = Cipher(algorithms.AES(key[:32]), modes.GCM(key[32:44]))
        encryptor = cipher.encryptor()
        
        ciphertext = encryptor.update(data) + encryptor.finalize()
        return encryptor.tag + ciphertext
    
    def post_quantum_decryption(self, encrypted_data: bytes, key: bytes) -> bytes:
        """Post-quantum cryptographic decryption"""
        tag = encrypted_data[:16]
        ciphertext = encrypted_data[16:]
        
        cipher = Cipher(algorithms.AES(key[:32]), modes.GCM(key[32:44], tag))
        decryptor = cipher.decryptor()
        
        return decryptor.update(ciphertext) + decryptor.finalize()
    
    def generate_security_report(self, session_data: Dict) -> Dict:
        """Generate comprehensive security report"""
        return {
            'session_id': session_data.get('session_id', 'unknown'),
            'quantum_key_length': session_data.get('key_length', 0),
            'error_rate': session_data.get('error_rate', 0.0),
            'intrusion_detected': session_data.get('intrusion_detected', False),
            'authentication_verified': session_data.get('auth_verified', False),
            'decoy_state_secure': session_data.get('decoy_secure', True),
            'security_level': self._calculate_security_level(session_data),
            'recommendations': self._generate_recommendations(session_data)
        }
    
    def _calculate_security_level(self, session_data: Dict) -> str:
        """Calculate overall security level"""
        score = 0
        
        if session_data.get('key_length', 0) >= 256:
            score += 25
        if session_data.get('error_rate', 1.0) < 0.1:
            score += 25
        if not session_data.get('intrusion_detected', True):
            score += 25
        if session_data.get('auth_verified', False):
            score += 25
        
        if score >= 90:
            return "MAXIMUM"
        elif score >= 70:
            return "HIGH"
        elif score >= 50:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _generate_recommendations(self, session_data: Dict) -> List[str]:
        """Generate security recommendations"""
        recommendations = []
        
        if session_data.get('error_rate', 0) > 0.1:
            recommendations.append("High error rate detected - check quantum channel quality")
        
        if session_data.get('intrusion_detected', False):
            recommendations.append("Potential eavesdropping detected - reinitialize QKD")
        
        if session_data.get('key_length', 0) < 256:
            recommendations.append("Increase quantum key length for better security")
        
        if not session_data.get('decoy_secure', True):
            recommendations.append("Decoy state analysis failed - implement stronger protocols")
        
        return recommendations