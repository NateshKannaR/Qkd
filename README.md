# Quantum-Secured Internet Prototype 🔐⚛️

A comprehensive implementation of quantum-secured communication using Quantum Key Distribution (QKD) and quantum entanglement protocols.

## 🌟 Features

### Core Quantum Technologies
- **BB84 Quantum Key Distribution**: Unconditionally secure key exchange
- **Quantum Entanglement**: Bell state generation and verification
- **Quantum Teleportation**: Secure quantum state transfer
- **Decoy State Protocol**: Enhanced security against photon-number-splitting attacks

### Network Infrastructure
- **Quantum Internet Protocol**: Multi-hop quantum routing
- **WebSocket-based Communication**: Real-time quantum network
- **Distributed Architecture**: Multiple quantum nodes support

### Advanced Security
- **Intrusion Detection**: Statistical eavesdropping detection
- **Quantum Authentication**: Wegman-Carter authentication codes
- **Post-Quantum Cryptography**: Backup encryption methods
- **Security Analysis**: Comprehensive threat assessment

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd Qkd

# Install dependencies
pip install -r requirements.txt
```

### Run the Demo

```bash
# Run comprehensive demonstration
python examples/quantum_demo.py
```

### Start Quantum Network

```bash
# Terminal 1: Start quantum server (Alice)
python network/quantum_server.py alice 8765

# Terminal 2: Start another server (Bob)
python network/quantum_server.py bob 8766

# Terminal 3: Connect client
python network/quantum_client.py client1 localhost 8765
```

## 📁 Project Structure

```
Qkd/
├── quantum_core/           # Core quantum algorithms
│   ├── qkd_engine.py      # BB84 protocol implementation
│   └── entanglement.py    # Quantum entanglement & teleportation
├── protocols/             # Network protocols
│   └── quantum_internet.py # Quantum internet protocol
├── network/               # Network infrastructure
│   ├── quantum_server.py  # Quantum communication server
│   └── quantum_client.py  # Interactive client
├── security/              # Security modules
│   └── quantum_security.py # Advanced security protocols
├── examples/              # Demonstrations
│   └── quantum_demo.py    # Comprehensive demo
├── tests/                 # Unit tests
│   └── test_quantum_core.py
└── requirements.txt       # Dependencies
```

## 🔬 Technical Implementation

### BB84 Quantum Key Distribution

The BB84 protocol implementation includes:

1. **Quantum Bit Generation**: Random bit and basis selection
2. **Photon Encoding**: Polarization-based encoding
3. **Quantum Channel**: Photon loss simulation
4. **Key Sifting**: Basis reconciliation
5. **Error Correction**: Cascade protocol simulation
6. **Privacy Amplification**: Universal hashing

```python
from quantum_core.qkd_engine import QuantumKeyDistribution

qkd = QuantumKeyDistribution(key_length=256)
alice_bits, alice_bases = qkd.generate_quantum_bits(10000)
# ... BB84 protocol steps
final_key = qkd.privacy_amplification(corrected_key, error_rate)
```

### Quantum Entanglement

Bell state generation and verification:

```python
from quantum_core.entanglement import QuantumEntanglement

entanglement = QuantumEntanglement()
bell_pairs = entanglement.generate_entangled_pairs(1000)
fidelity = entanglement.verify_entanglement(measurements)
```

### Secure Communication

Quantum-secured message exchange:

```python
from protocols.quantum_internet import QuantumInternetProtocol

alice = QuantumInternetProtocol("Alice")
await alice.establish_quantum_channel("Bob")
encrypted = alice.quantum_encrypt("Secret message", "Bob")
```

## 🛡️ Security Features

### Intrusion Detection

Statistical analysis for eavesdropping detection:

- Error rate monitoring
- Variance analysis
- Threshold-based alerts
- Confidence scoring

### Quantum Authentication

Wegman-Carter authentication using quantum keys:

```python
from security.quantum_security import QuantumSecurityManager

security = QuantumSecurityManager()
auth_tag = security.quantum_authentication(message, quantum_key, node_id)
verified = security.verify_quantum_authentication(message, auth_tag, node_id)
```

### Decoy State Protocol

Enhanced security against sophisticated attacks:

- Variable photon intensities
- Statistical security analysis
- Attack detection capabilities

## 📊 Performance Metrics

### Key Generation Rates
- **Sifting Efficiency**: ~25-50% (typical for BB84)
- **Error Correction**: <11% error threshold
- **Final Key Rate**: Depends on channel conditions

### Security Parameters
- **Quantum Bit Error Rate (QBER)**: <11% for security
- **Bell Inequality Violation**: >2.0 for entanglement verification
- **Authentication Security**: Information-theoretic

### Network Performance
- **Multi-hop Routing**: Supported
- **Real-time Communication**: WebSocket-based
- **Scalability**: Distributed architecture

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python tests/test_quantum_core.py
```

### Test Coverage
- BB84 protocol components
- Quantum entanglement verification
- Security protocol validation
- Network communication

## 🔧 Configuration

### Quantum Parameters

```python
# QKD Configuration
qkd = QuantumKeyDistribution(
    key_length=256,           # Target key length
    photon_loss_rate=0.1,     # Channel loss rate
    error_threshold=0.11      # Security threshold
)

# Security Configuration
security = QuantumSecurityManager()
security.intrusion_threshold = 0.15  # Intrusion detection threshold
```

### Network Settings

```python
# Server Configuration
server = QuantumServer(
    node_id="alice",
    host="localhost",
    port=8765
)
```

## 🌐 Use Cases

### Secure Communications
- Government communications
- Financial transactions
- Healthcare data exchange
- Critical infrastructure

### Research Applications
- Quantum networking research
- Protocol development
- Security analysis
- Educational demonstrations

### Future Extensions
- Quantum internet backbone
- Satellite-based QKD
- Quantum cloud computing
- IoT security

## 📈 Roadmap

### Phase 1: Core Implementation ✅
- BB84 protocol
- Basic entanglement
- Simple networking

### Phase 2: Advanced Features ✅
- Decoy state protocol
- Security analysis
- Multi-hop routing

### Phase 3: Future Enhancements
- Hardware integration
- Satellite communication
- Quantum repeaters
- Large-scale networks

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Charles Bennett and Gilles Brassard for the BB84 protocol
- John Bell for Bell's theorem and quantum entanglement theory
- The quantum cryptography research community
- IBM Qiskit for quantum computing tools

## 📚 References

1. Bennett, C. H., & Brassard, G. (1984). Quantum cryptography: Public key distribution and coin tossing.
2. Ekert, A. K. (1991). Quantum cryptography based on Bell's theorem.
3. Lo, H. K., & Chau, H. F. (1999). Unconditional security of quantum key distribution over arbitrarily long distances.
4. Shor, P. W., & Preskill, J. (2000). Simple proof of security of the BB84 quantum key distribution protocol.

---

**⚠️ Disclaimer**: This is a research prototype for educational and demonstration purposes. For production quantum cryptography systems, use certified hardware and implementations.

**🔬 Research Note**: This implementation simulates quantum phenomena using classical computers. Real quantum effects require actual quantum hardware.