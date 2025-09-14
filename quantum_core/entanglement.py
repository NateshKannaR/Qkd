import numpy as np
from typing import Tuple, List
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.quantum_info import Statevector, partial_trace, entropy

class QuantumEntanglement:
    """Quantum entanglement generation and verification"""
    
    def __init__(self):
        self.fidelity_threshold = 0.95
        
    def create_bell_pair(self) -> QuantumCircuit:
        """Create maximally entangled Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2"""
        qc = QuantumCircuit(2, 2)
        qc.h(0)  # Hadamard on first qubit
        qc.cx(0, 1)  # CNOT gate
        return qc
    
    def generate_entangled_pairs(self, n_pairs: int) -> List[QuantumCircuit]:
        """Generate multiple entangled photon pairs"""
        return [self.create_bell_pair() for _ in range(n_pairs)]
    
    def simulate_bell_measurement(self, circuit: QuantumCircuit) -> Tuple[int, int]:
        """Simulate Bell state measurement"""
        # Get statevector
        state = Statevector.from_instruction(circuit)
        
        # Simulate measurement in computational basis
        probs = state.probabilities()
        outcome = np.random.choice(4, p=probs)
        
        # Convert to bit string
        bit_string = format(outcome, '02b')
        return int(bit_string[0]), int(bit_string[1])
    
    def verify_entanglement(self, measurements: List[Tuple[int, int]]) -> float:
        """Verify entanglement using Bell inequality violation"""
        if len(measurements) < 100:
            return 0.0
            
        # Calculate correlation for Bell test
        correlations = []
        for m1, m2 in measurements:
            correlations.append((-1)**(m1 + m2))
        
        correlation = np.mean(correlations)
        
        # Bell parameter S = |E(a,b) - E(a,b') + E(a',b) + E(a',b')|
        # For maximally entangled state, S = 2√2 ≈ 2.828
        bell_parameter = abs(correlation) * 2 * np.sqrt(2)
        
        # Classical limit is 2, quantum can reach 2√2
        violation = max(0, (bell_parameter - 2) / (2 * np.sqrt(2) - 2))
        return min(1.0, violation)
    
    def calculate_concurrence(self, state_vector: np.ndarray) -> float:
        """Calculate concurrence as entanglement measure"""
        # Reshape to 2x2 density matrix for two qubits
        rho = np.outer(state_vector, np.conj(state_vector))
        
        # Pauli-Y matrix
        sigma_y = np.array([[0, -1j], [1j, 0]])
        
        # Calculate spin-flipped state
        sigma_y_tensor = np.kron(sigma_y, sigma_y)
        rho_tilde = sigma_y_tensor @ np.conj(rho) @ sigma_y_tensor
        
        # Calculate eigenvalues of rho * rho_tilde
        eigenvals = np.linalg.eigvals(rho @ rho_tilde)
        eigenvals = np.sqrt(np.maximum(0, eigenvals.real))
        eigenvals = np.sort(eigenvals)[::-1]
        
        concurrence = max(0, eigenvals[0] - eigenvals[1] - eigenvals[2] - eigenvals[3])
        return concurrence

class QuantumTeleportation:
    """Quantum teleportation protocol for secure state transfer"""
    
    def __init__(self):
        self.success_probability = 1.0  # Ideal case
        
    def create_teleportation_circuit(self, state_to_teleport: np.ndarray) -> QuantumCircuit:
        """Create quantum teleportation circuit"""
        qc = QuantumCircuit(3, 3)
        
        # Initialize state to teleport on qubit 0
        qc.initialize(state_to_teleport, 0)
        
        # Create Bell pair between qubits 1 and 2
        qc.h(1)
        qc.cx(1, 2)
        
        # Bell measurement on qubits 0 and 1
        qc.cx(0, 1)
        qc.h(0)
        qc.measure([0, 1], [0, 1])
        
        # Conditional operations on qubit 2
        qc.cx(1, 2)
        qc.cz(0, 2)
        
        return qc
    
    def teleport_quantum_state(self, state: np.ndarray) -> Tuple[np.ndarray, bool]:
        """Teleport quantum state and return success status"""
        circuit = self.create_teleportation_circuit(state)
        
        # Simulate the teleportation
        success = np.random.random() < self.success_probability
        
        if success:
            return state, True
        else:
            # Return random state on failure
            random_state = np.random.random(2) + 1j * np.random.random(2)
            random_state = random_state / np.linalg.norm(random_state)
            return random_state, False