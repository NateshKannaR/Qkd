import asyncio
import json
import time
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import numpy as np
from quantum_core.qkd_engine import QuantumKeyDistribution, SecurityError
from quantum_core.entanglement import QuantumEntanglement

@dataclass
class QuantumNode:
    node_id: str
    address: str
    port: int
    public_key: bytes
    quantum_keys: Dict[str, np.ndarray]
    entangled_pairs: List[int]

class QuantumInternetProtocol:
    """Quantum Internet Protocol with QKD and entanglement distribution"""
    
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.qkd = QuantumKeyDistribution()
        self.entanglement = QuantumEntanglement()
        self.routing_table: Dict[str, str] = {}
        self.quantum_keys: Dict[str, np.ndarray] = {}
        self.active_connections: Dict[str, QuantumNode] = {}
        
    async def establish_quantum_channel(self, target_node: str, n_photons: int = 10000) -> bool:
        """Establish quantum-secured channel using BB84 protocol"""
        try:
            print(f"[{self.node_id}] Initiating QKD with {target_node}")
            
            # Alice generates random bits and bases
            alice_bits, alice_bases = self.qkd.generate_quantum_bits(n_photons)
            
            # Encode into photons
            photons = self.qkd.encode_photons(alice_bits, alice_bases)
            
            # Simulate quantum channel transmission
            received_photons = self.qkd.quantum_channel_transmission(photons)
            
            # Bob measures with random bases
            bob_bases = np.random.randint(0, 2, n_photons)
            bob_measurements = self.qkd.measure_photons(received_photons, bob_bases)
            
            # Key sifting
            sifted_alice, sifted_bob = self.qkd.sift_keys(
                alice_bits, alice_bases, bob_measurements, bob_bases
            )
            
            print(f"[{self.node_id}] Sifted key length: {len(sifted_alice)}")
            
            # Error correction and privacy amplification
            corrected_key, error_rate = self.qkd.error_correction(sifted_alice, sifted_bob)
            final_key = self.qkd.privacy_amplification(corrected_key, error_rate)
            
            # Store quantum key
            self.quantum_keys[target_node] = final_key
            
            print(f"[{self.node_id}] QKD successful! Key length: {len(final_key)}, Error rate: {error_rate:.3f}")
            return True
            
        except SecurityError as e:
            print(f"[{self.node_id}] QKD failed: {e}")
            return False
    
    async def distribute_entanglement(self, target_node: str, n_pairs: int = 1000) -> bool:
        """Distribute entangled photon pairs"""
        print(f"[{self.node_id}] Distributing {n_pairs} entangled pairs to {target_node}")
        
        # Generate entangled pairs
        pairs = self.entanglement.generate_entangled_pairs(n_pairs)
        
        # Simulate distribution and measurement
        measurements = []
        for pair in pairs:
            m1, m2 = self.entanglement.simulate_bell_measurement(pair)
            measurements.append((m1, m2))
        
        # Verify entanglement quality
        entanglement_fidelity = self.entanglement.verify_entanglement(measurements)
        
        if entanglement_fidelity > 0.8:
            print(f"[{self.node_id}] Entanglement verified! Fidelity: {entanglement_fidelity:.3f}")
            return True
        else:
            print(f"[{self.node_id}] Entanglement verification failed. Fidelity: {entanglement_fidelity:.3f}")
            return False
    
    def quantum_encrypt(self, message: str, target_node: str) -> Optional[bytes]:
        """Encrypt message using quantum-distributed key"""
        if target_node not in self.quantum_keys:
            print(f"[{self.node_id}] No quantum key available for {target_node}")
            return None
        
        key = self.quantum_keys[target_node]
        message_bytes = message.encode('utf-8')
        
        # One-time pad encryption (information-theoretically secure)
        key_bytes = np.packbits(key[:len(message_bytes) * 8])
        encrypted = bytes(a ^ b for a, b in zip(message_bytes, key_bytes))
        
        # Consume used key bits (perfect forward secrecy)
        self.quantum_keys[target_node] = key[len(message_bytes) * 8:]
        
        return encrypted
    
    def quantum_decrypt(self, encrypted_data: bytes, source_node: str) -> Optional[str]:
        """Decrypt message using quantum-distributed key"""
        if source_node not in self.quantum_keys:
            print(f"[{self.node_id}] No quantum key available for {source_node}")
            return None
        
        key = self.quantum_keys[source_node]
        key_bytes = np.packbits(key[:len(encrypted_data) * 8])
        
        # One-time pad decryption
        decrypted = bytes(a ^ b for a, b in zip(encrypted_data, key_bytes))
        
        # Consume used key bits
        self.quantum_keys[source_node] = key[len(encrypted_data) * 8:]
        
        return decrypted.decode('utf-8')
    
    async def quantum_route_message(self, message: str, destination: str, path: List[str]) -> bool:
        """Route message through quantum network with hop-by-hop encryption"""
        current_message = message
        
        for i, next_hop in enumerate(path):
            print(f"[{self.node_id}] Routing to {next_hop} (hop {i+1}/{len(path)})")
            
            # Encrypt for next hop
            encrypted = self.quantum_encrypt(current_message, next_hop)
            if encrypted is None:
                return False
            
            # In real implementation, send over classical channel
            # Here we simulate the transmission
            await asyncio.sleep(0.1)  # Simulate network delay
            
            if next_hop == destination:
                print(f"[{self.node_id}] Message delivered to {destination}")
                return True
        
        return False
    
    def get_network_status(self) -> Dict:
        """Get current quantum network status"""
        return {
            'node_id': self.node_id,
            'quantum_keys': {node: len(key) for node, key in self.quantum_keys.items()},
            'active_connections': len(self.active_connections),
            'routing_table_size': len(self.routing_table)
        }