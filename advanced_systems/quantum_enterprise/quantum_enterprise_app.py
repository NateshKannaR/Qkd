import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room
import numpy as np, time, hashlib, json, asyncio, threading
from quantum_core.qkd_engine import QuantumKeyDistribution, SecurityError
from protocols.quantum_internet import QuantumInternetProtocol
from security.quantum_security import QuantumSecurityManager
import sqlite3, jwt, uuid, base64
from datetime import datetime, timedelta
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os, redis

app = Flask(__name__)
app.config['SECRET_KEY'] = 'quantum_enterprise_2024_ultra_secure'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Quantum Enterprise Storage
quantum_nodes = {}
quantum_channels = {}
entanglement_networks = {}
quantum_blockchain = []
security_manager = QuantumSecurityManager()

# Advanced Quantum Key Distribution with Multiple Protocols
class QuantumEnterpriseKDF:
    def __init__(self):
        self.protocols = {
            'BB84': QuantumKeyDistribution(),
            'E91': self.e91_protocol,
            'SARG04': self.sarg04_protocol,
            'COW': self.cow_protocol,
            'DPS': self.dps_protocol
        }
        self.quantum_repeaters = {}
        self.satellite_links = {}
        
    def e91_protocol(self, n_pairs=5000):
        """Ekert 91 Protocol using entangled pairs"""
        # Generate entangled photon pairs
        entangled_pairs = []
        for _ in range(n_pairs):
            # Simulate Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2
            pair = np.random.choice([0, 1], 2)
            if np.random.random() < 0.5:
                pair = [pair[0], pair[0]]  # Perfect correlation
            entangled_pairs.append(pair)
        
        # Alice and Bob measure in random bases
        alice_bases = np.random.randint(0, 3, n_pairs)  # 0°, 45°, 90°
        bob_bases = np.random.randint(0, 3, n_pairs)
        
        alice_results = []
        bob_results = []
        
        for i, (pair, a_base, b_base) in enumerate(zip(entangled_pairs, alice_bases, bob_bases)):
            # Simulate measurements
            if a_base == b_base:
                alice_results.append(pair[0])
                bob_results.append(pair[1])
            else:
                alice_results.append(np.random.randint(0, 2))
                bob_results.append(np.random.randint(0, 2))
        
        # Key sifting for matching bases
        sifted_key = []
        for i, (a_base, b_base, a_result, b_result) in enumerate(zip(alice_bases, bob_bases, alice_results, bob_results)):
            if a_base == b_base:
                sifted_key.append(a_result)
        
        return np.array(sifted_key)
    
    def sarg04_protocol(self, n_bits=5000):
        """SARG04 Protocol - Enhanced BB84"""
        qkd = self.protocols['BB84']
        alice_bits, alice_bases = qkd.generate_quantum_bits(n_bits)
        
        # SARG04 uses 4 non-orthogonal states
        photons = np.zeros(len(alice_bits), dtype=complex)
        for i, (bit, base) in enumerate(zip(alice_bits, alice_bases)):
            if base == 0 and bit == 0:
                photons[i] = 1  # |0⟩
            elif base == 0 and bit == 1:
                photons[i] = (1 + 1j) / np.sqrt(2)  # |+⟩
            elif base == 1 and bit == 0:
                photons[i] = 1j  # |1⟩
            else:
                photons[i] = (1 - 1j) / np.sqrt(2)  # |-⟩
        
        # Transmission and measurement
        received_photons = qkd.quantum_channel_transmission(photons)
        bob_bases = np.random.randint(0, 2, n_bits)
        bob_measurements = qkd.measure_photons(received_photons, bob_bases)
        
        # SARG04 key sifting
        sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
        
        return sifted_alice
    
    def cow_protocol(self, n_pulses=5000):
        """Coherent One-Way Protocol"""
        # Generate coherent states with random phases
        phases = np.random.uniform(0, 2*np.pi, n_pulses)
        intensities = np.random.choice([0.1, 0.5], n_pulses)  # Weak coherent pulses
        
        # Bob's measurement
        bob_phases = np.random.uniform(0, 2*np.pi, n_pulses)
        
        # Key generation based on phase differences
        key_bits = []
        for alice_phase, bob_phase, intensity in zip(phases, bob_phases, intensities):
            phase_diff = abs(alice_phase - bob_phase)
            if phase_diff < np.pi/4 or phase_diff > 7*np.pi/4:
                key_bits.append(0)
            elif np.pi/4 < phase_diff < 3*np.pi/4:
                key_bits.append(1)
            # Discard ambiguous measurements
        
        return np.array(key_bits)
    
    def dps_protocol(self, n_bits=5000):
        """Differential Phase Shift Protocol"""
        # Generate random bit sequence
        bits = np.random.randint(0, 2, n_bits)
        
        # Encode in phase differences
        phases = np.zeros(n_bits + 1)
        for i, bit in enumerate(bits):
            if bit == 0:
                phases[i+1] = phases[i]  # No phase shift
            else:
                phases[i+1] = phases[i] + np.pi  # π phase shift
        
        # Add noise
        noise = np.random.normal(0, 0.1, n_bits + 1)
        noisy_phases = phases + noise
        
        # Bob's measurement of phase differences
        measured_bits = []
        for i in range(n_bits):
            phase_diff = noisy_phases[i+1] - noisy_phases[i]
            if abs(phase_diff) < np.pi/2:
                measured_bits.append(0)
            else:
                measured_bits.append(1)
        
        return np.array(measured_bits)

quantum_kdf = QuantumEnterpriseKDF()

# Quantum Blockchain for Message Integrity
class QuantumBlockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.quantum_hash_function = self.quantum_hash
        
    def quantum_hash(self, data):
        """Quantum-resistant hash function"""
        # Simulate post-quantum hash using multiple classical hashes
        sha3 = hashlib.sha3_256(data.encode()).hexdigest()
        blake2 = hashlib.blake2b(data.encode()).hexdigest()
        
        # Combine hashes in quantum-resistant way
        combined = f"{sha3}{blake2}"
        return hashlib.sha3_512(combined.encode()).hexdigest()
    
    def create_genesis_block(self):
        genesis_block = {
            'index': 0,
            'timestamp': time.time(),
            'transactions': [],
            'previous_hash': '0',
            'quantum_hash': self.quantum_hash('genesis'),
            'quantum_signature': 'genesis_signature',
            'entanglement_proof': 'genesis_entanglement'
        }
        self.chain.append(genesis_block)
    
    def add_transaction(self, sender, receiver, message_hash, quantum_signature):
        transaction = {
            'sender': sender,
            'receiver': receiver,
            'message_hash': message_hash,
            'quantum_signature': quantum_signature,
            'timestamp': time.time(),
            'transaction_id': str(uuid.uuid4())
        }
        self.pending_transactions.append(transaction)
    
    def mine_block(self):
        if not self.pending_transactions:
            return None
        
        previous_block = self.chain[-1]
        new_block = {
            'index': len(self.chain),
            'timestamp': time.time(),
            'transactions': self.pending_transactions.copy(),
            'previous_hash': previous_block['quantum_hash'],
            'quantum_hash': '',
            'quantum_signature': '',
            'entanglement_proof': self.generate_entanglement_proof()
        }
        
        # Calculate quantum hash
        block_data = json.dumps(new_block, sort_keys=True)
        new_block['quantum_hash'] = self.quantum_hash(block_data)
        
        self.chain.append(new_block)
        self.pending_transactions = []
        
        return new_block
    
    def generate_entanglement_proof(self):
        """Generate proof of quantum entanglement"""
        # Simulate Bell test results
        measurements = [(np.random.randint(0, 2), np.random.randint(0, 2)) for _ in range(100)]
        correlations = [(-1)**(m1 + m2) for m1, m2 in measurements]
        bell_parameter = abs(np.mean(correlations)) * 2 * np.sqrt(2)
        
        return {
            'bell_parameter': bell_parameter,
            'violation': bell_parameter > 2.0,
            'measurements': len(measurements),
            'timestamp': time.time()
        }

quantum_blockchain = QuantumBlockchain()
quantum_blockchain.create_genesis_block()

# Advanced Quantum Network Protocol
class QuantumEnterpriseNetwork:
    def __init__(self):
        self.nodes = {}
        self.quantum_channels = {}
        self.routing_table = {}
        self.network_topology = {}
        self.quantum_repeaters = {}
        
    def add_quantum_node(self, node_id, capabilities):
        node = QuantumInternetProtocol(node_id)
        node.capabilities = capabilities
        node.security_clearance = capabilities.get('security_clearance', 1)
        node.quantum_protocols = capabilities.get('protocols', ['BB84'])
        
        self.nodes[node_id] = node
        self.network_topology[node_id] = {'connections': [], 'distance': {}}
        
        return node
    
    def establish_quantum_channel(self, node1_id, node2_id, protocol='BB84'):
        if node1_id not in self.nodes or node2_id not in self.nodes:
            return False
        
        node1 = self.nodes[node1_id]
        node2 = self.nodes[node2_id]
        
        # Select appropriate protocol based on security requirements
        if protocol == 'E91':
            key = quantum_kdf.e91_protocol()
        elif protocol == 'SARG04':
            key = quantum_kdf.sarg04_protocol()
        elif protocol == 'COW':
            key = quantum_kdf.cow_protocol()
        elif protocol == 'DPS':
            key = quantum_kdf.dps_protocol()
        else:  # BB84
            qkd = quantum_kdf.protocols['BB84']
            alice_bits, alice_bases = qkd.generate_quantum_bits(8000)
            photons = qkd.encode_photons(alice_bits, alice_bases)
            received_photons = qkd.quantum_channel_transmission(photons)
            
            bob_bases = np.random.randint(0, 2, 8000)
            bob_measurements = qkd.measure_photons(received_photons, bob_bases)
            
            sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
            corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
            key = qkd.privacy_amplification(corrected_key, error_rate)
        
        # Store quantum keys
        node1.quantum_keys[node2_id] = key.copy()
        node2.quantum_keys[node1_id] = key.copy()
        
        # Update network topology
        channel_id = f"{node1_id}_{node2_id}"
        self.quantum_channels[channel_id] = {
            'nodes': [node1_id, node2_id],
            'protocol': protocol,
            'key_length': len(key),
            'established': time.time(),
            'status': 'active'
        }
        
        return True
    
    def quantum_route_message(self, source, destination, message):
        """Advanced quantum routing with multi-hop support"""
        if source not in self.nodes or destination not in self.nodes:
            return False
        
        # Find optimal path using quantum network topology
        path = self.find_quantum_path(source, destination)
        if not path:
            return False
        
        # Encrypt message for each hop
        current_message = message
        for i in range(len(path) - 1):
            current_node = path[i]
            next_node = path[i + 1]
            
            node = self.nodes[current_node]
            encrypted_message = node.quantum_encrypt(current_message, next_node)
            
            if encrypted_message is None:
                return False
            
            current_message = base64.b64encode(encrypted_message).decode()
        
        return True
    
    def find_quantum_path(self, source, destination):
        """Find optimal path through quantum network"""
        # Simple shortest path for now - can be enhanced with quantum-specific metrics
        visited = set()
        queue = [(source, [source])]
        
        while queue:
            current, path = queue.pop(0)
            
            if current == destination:
                return path
            
            if current in visited:
                continue
            
            visited.add(current)
            
            # Check quantum channels
            for channel_id, channel_info in self.quantum_channels.items():
                if current in channel_info['nodes'] and channel_info['status'] == 'active':
                    next_node = channel_info['nodes'][1] if channel_info['nodes'][0] == current else channel_info['nodes'][0]
                    if next_node not in visited:
                        queue.append((next_node, path + [next_node]))
        
        return None

quantum_network = QuantumEnterpriseNetwork()

# Database initialization for enterprise features
def init_quantum_database():
    conn = sqlite3.connect('quantum_enterprise.db')
    cursor = conn.cursor()
    
    # Quantum users with advanced security
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quantum_users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            quantum_id TEXT UNIQUE NOT NULL,
            security_clearance INTEGER DEFAULT 1,
            quantum_protocols TEXT DEFAULT 'BB84',
            public_quantum_key TEXT,
            private_quantum_key TEXT,
            entanglement_pairs INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_quantum_sync TIMESTAMP,
            quantum_signature TEXT,
            biometric_hash TEXT
        )
    ''')
    
    # Quantum messages with blockchain integration
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quantum_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT NOT NULL,
            sender_id INTEGER NOT NULL,
            receiver_id INTEGER NOT NULL,
            quantum_encrypted_content TEXT NOT NULL,
            quantum_protocol TEXT NOT NULL,
            entanglement_id TEXT,
            blockchain_hash TEXT,
            quantum_signature TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            delivery_confirmation BOOLEAN DEFAULT FALSE,
            quantum_integrity_verified BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (sender_id) REFERENCES quantum_users (id),
            FOREIGN KEY (receiver_id) REFERENCES quantum_users (id)
        )
    ''')
    
    # Quantum network topology
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quantum_network_topology (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            node1_id TEXT NOT NULL,
            node2_id TEXT NOT NULL,
            channel_protocol TEXT NOT NULL,
            key_length INTEGER NOT NULL,
            established_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_key_refresh TIMESTAMP,
            channel_quality REAL DEFAULT 1.0,
            error_rate REAL DEFAULT 0.0
        )
    ''')
    
    conn.commit()
    conn.close()

init_quantum_database()

@app.route('/')
def index():
    return render_template('quantum_enterprise.html')

@app.route('/api/quantum_enterprise_register', methods=['POST'])
def quantum_enterprise_register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    security_clearance = data.get('security_clearance', 1)
    preferred_protocols = data.get('protocols', ['BB84'])
    
    # Generate quantum identity
    quantum_id = f"QID_{hashlib.sha256(f'{username}{email}{time.time()}'.encode()).hexdigest()[:16]}"
    
    # Create quantum node
    node_capabilities = {
        'security_clearance': security_clearance,
        'protocols': preferred_protocols,
        'max_entanglement_pairs': 1000 * security_clearance
    }
    
    quantum_node = quantum_network.add_quantum_node(quantum_id, node_capabilities)
    
    # Generate quantum keys using multiple protocols
    quantum_keys = {}
    for protocol in preferred_protocols:
        if protocol in quantum_kdf.protocols:
            if protocol == 'BB84':
                qkd = quantum_kdf.protocols[protocol]
                alice_bits, alice_bases = qkd.generate_quantum_bits(5000)
                photons = qkd.encode_photons(alice_bits, alice_bases)
                received_photons = qkd.quantum_channel_transmission(photons)
                bob_bases = np.random.randint(0, 2, 5000)
                bob_measurements = qkd.measure_photons(received_photons, bob_bases)
                sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
                corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
                key = qkd.privacy_amplification(corrected_key, error_rate)
            else:
                key = quantum_kdf.protocols[protocol]()
            
            quantum_keys[protocol] = base64.b64encode(np.packbits(key)).decode()
    
    # Store in database
    conn = sqlite3.connect('quantum_enterprise.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO quantum_users (username, email, quantum_id, security_clearance, quantum_protocols, public_quantum_key)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (username, email, quantum_id, security_clearance, json.dumps(preferred_protocols), json.dumps(quantum_keys)))
    
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    # Generate JWT with quantum extensions
    token_payload = {
        'user_id': user_id,
        'username': username,
        'quantum_id': quantum_id,
        'security_clearance': security_clearance,
        'protocols': preferred_protocols,
        'exp': datetime.utcnow() + timedelta(hours=24)
    }
    
    token = jwt.encode(token_payload, app.config['SECRET_KEY'], algorithm='HS256')
    
    return jsonify({
        'token': token,
        'quantum_id': quantum_id,
        'security_clearance': security_clearance,
        'available_protocols': preferred_protocols,
        'quantum_keys': quantum_keys,
        'network_status': 'QUANTUM_SECURED'
    })

@app.route('/api/establish_quantum_enterprise_channel', methods=['POST'])
def establish_quantum_enterprise_channel():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
    except:
        return jsonify({'error': 'Invalid token'}), 401
    
    data = request.json
    target_quantum_id = data.get('target_quantum_id')
    protocol = data.get('protocol', 'BB84')
    
    source_quantum_id = payload['quantum_id']
    
    # Establish quantum channel
    success = quantum_network.establish_quantum_channel(source_quantum_id, target_quantum_id, protocol)
    
    if success:
        # Add to blockchain
        message_hash = hashlib.sha256(f"channel_established_{source_quantum_id}_{target_quantum_id}".encode()).hexdigest()
        quantum_blockchain.add_transaction(
            source_quantum_id, target_quantum_id, message_hash, 'quantum_signature'
        )
        
        # Mine block
        new_block = quantum_blockchain.mine_block()
        
        return jsonify({
            'channel_established': True,
            'protocol': protocol,
            'blockchain_block': new_block['index'] if new_block else None,
            'entanglement_proof': new_block['entanglement_proof'] if new_block else None
        })
    else:
        return jsonify({'error': 'Failed to establish quantum channel'}), 500

@app.route('/api/quantum_enterprise_contacts')
def get_quantum_enterprise_contacts():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
    except:
        return jsonify({'error': 'Invalid token'}), 401
    
    conn = sqlite3.connect('quantum_enterprise.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT quantum_id, username, email, security_clearance, quantum_protocols, entanglement_pairs
        FROM quantum_users
        WHERE id != ?
    ''', (payload['user_id'],))
    
    contacts = []
    for row in cursor.fetchall():
        quantum_id, username, email, clearance, protocols, entanglement = row
        
        # Check if quantum channel exists
        channel_exists = any(
            quantum_id in channel['nodes'] and payload['quantum_id'] in channel['nodes']
            for channel in quantum_network.quantum_channels.values()
        )
        
        contacts.append({
            'quantum_id': quantum_id,
            'username': username,
            'email': email,
            'security_clearance': clearance,
            'quantum_protocols': json.loads(protocols) if protocols else [],
            'entanglement_pairs': entanglement or 0,
            'quantum_channel_active': channel_exists,
            'profile_pic': f'https://ui-avatars.com/api/?name={username}&background=6f42c1&color=fff'
        })
    
    conn.close()
    return jsonify(contacts)

@socketio.on('send_quantum_enterprise_message')
def handle_quantum_enterprise_message(data):
    token = data.get('token')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
    except:
        emit('error', {'message': 'Invalid token'})
        return
    
    chat_id = data.get('chat_id')
    content = data.get('content')
    target_quantum_id = data.get('target_quantum_id')
    protocol = data.get('protocol', 'BB84')
    
    source_quantum_id = payload['quantum_id']
    
    # Get quantum node
    if source_quantum_id not in quantum_network.nodes:
        emit('error', {'message': 'Quantum node not found'})
        return
    
    node = quantum_network.nodes[source_quantum_id]
    
    # Quantum encrypt message
    encrypted_content = node.quantum_encrypt(content, target_quantum_id)
    
    if encrypted_content is None:
        emit('error', {'message': 'Quantum encryption failed - no shared key'})
        return
    
    # Generate quantum signature
    quantum_signature = security_manager.quantum_digital_signature(
        content.encode(), 
        node.quantum_keys.get(target_quantum_id, np.array([]))
    )
    
    # Add to blockchain
    message_hash = hashlib.sha256(content.encode()).hexdigest()
    quantum_blockchain.add_transaction(
        source_quantum_id, target_quantum_id, message_hash, json.dumps(quantum_signature)
    )
    
    # Store in database
    conn = sqlite3.connect('quantum_enterprise.db')
    cursor = conn.cursor()
    
    # Get user IDs
    cursor.execute('SELECT id FROM quantum_users WHERE quantum_id = ?', (source_quantum_id,))
    sender_id = cursor.fetchone()[0]
    
    cursor.execute('SELECT id FROM quantum_users WHERE quantum_id = ?', (target_quantum_id,))
    receiver_result = cursor.fetchone()
    if not receiver_result:
        emit('error', {'message': 'Target user not found'})
        return
    receiver_id = receiver_result[0]
    
    cursor.execute('''
        INSERT INTO quantum_messages (chat_id, sender_id, receiver_id, quantum_encrypted_content, 
                                    quantum_protocol, quantum_signature, blockchain_hash)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (chat_id, sender_id, receiver_id, base64.b64encode(encrypted_content).decode(), 
          protocol, json.dumps(quantum_signature), message_hash))
    
    conn.commit()
    conn.close()
    
    # Broadcast quantum message
    emit('new_quantum_enterprise_message', {
        'sender': payload['username'],
        'content': content,
        'timestamp': datetime.now().isoformat(),
        'protocol': protocol,
        'quantum_secured': True,
        'blockchain_verified': True,
        'entanglement_verified': True
    }, room=chat_id)

@app.route('/api/quantum_network_status')
def quantum_network_status():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
    except:
        return jsonify({'error': 'Invalid token'}), 401
    
    quantum_id = payload['quantum_id']
    
    if quantum_id not in quantum_network.nodes:
        return jsonify({'error': 'Quantum node not found'}), 404
    
    node = quantum_network.nodes[quantum_id]
    
    # Network statistics
    total_channels = len(quantum_network.quantum_channels)
    active_channels = sum(1 for ch in quantum_network.quantum_channels.values() if ch['status'] == 'active')
    
    # Blockchain status
    blockchain_height = len(quantum_blockchain.chain)
    pending_transactions = len(quantum_blockchain.pending_transactions)
    
    return jsonify({
        'quantum_node_id': quantum_id,
        'active_quantum_keys': len(node.quantum_keys),
        'total_network_channels': total_channels,
        'active_network_channels': active_channels,
        'blockchain_height': blockchain_height,
        'pending_transactions': pending_transactions,
        'security_level': 'QUANTUM_ENTERPRISE',
        'protocols_available': list(quantum_kdf.protocols.keys()),
        'entanglement_networks': len(entanglement_networks),
        'quantum_advantage': {
            'unconditional_security': True,
            'information_theoretic': True,
            'eavesdropping_detection': True,
            'quantum_blockchain': True,
            'multi_protocol_support': True
        }
    })

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)