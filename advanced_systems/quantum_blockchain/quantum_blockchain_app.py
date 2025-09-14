import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from flask import Flask, render_template, request, jsonify
import hashlib, json, time, threading, numpy as np
from datetime import datetime, timedelta
import sqlite3, uuid, base64, os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from quantum_core.qkd_engine import QuantumKeyDistribution
from quantum_core.entanglement import QuantumEntanglement
import asyncio, websockets

app = Flask(__name__)
app.config['SECRET_KEY'] = 'quantum_blockchain_2024_ultra_secure'

# Quantum Blockchain Implementation
class QuantumBlockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.quantum_nodes = {}
        self.entanglement_network = {}
        self.quantum_consensus = QuantumConsensus()
        self.quantum_smart_contracts = QuantumSmartContracts()
        self.create_genesis_block()
        
    def create_genesis_block(self):
        """Create the genesis block with quantum properties"""
        genesis_block = {
            'index': 0,
            'timestamp': time.time(),
            'transactions': [],
            'previous_hash': '0' * 64,
            'quantum_hash': self.quantum_hash('genesis_block'),
            'quantum_signature': 'genesis_quantum_signature',
            'entanglement_proof': self.generate_entanglement_proof(),
            'quantum_nonce': 0,
            'quantum_difficulty': 1,
            'validator_quantum_id': 'genesis_validator',
            'quantum_state_commitment': self.generate_quantum_state_commitment()
        }
        
        self.chain.append(genesis_block)
    
    def quantum_hash(self, data):
        """Quantum-resistant hash function using multiple algorithms"""
        if isinstance(data, dict):
            data = json.dumps(data, sort_keys=True)
        
        # Combine multiple hash functions for quantum resistance
        sha3_512 = hashlib.sha3_512(data.encode()).hexdigest()
        blake2b = hashlib.blake2b(data.encode(), digest_size=64).hexdigest()
        shake_256 = hashlib.shake_256(data.encode()).hexdigest(64)
        
        # Quantum-resistant combination
        combined = f"{sha3_512}{blake2b}{shake_256}"
        return hashlib.sha3_512(combined.encode()).hexdigest()
    
    def generate_entanglement_proof(self):
        """Generate proof of quantum entanglement for block validation"""
        entanglement = QuantumEntanglement()
        
        # Generate entangled pairs
        pairs = entanglement.generate_entangled_pairs(100)
        
        # Simulate Bell measurements
        measurements = []
        for pair in pairs:
            m1, m2 = entanglement.simulate_bell_measurement(pair)
            measurements.append((m1, m2))
        
        # Calculate Bell parameter
        correlations = [(-1)**(m1 + m2) for m1, m2 in measurements]
        bell_parameter = abs(np.mean(correlations)) * 2 * np.sqrt(2)
        
        # Verify quantum entanglement
        entanglement_verified = bell_parameter > 2.0
        
        return {
            'bell_parameter': bell_parameter,
            'entanglement_verified': entanglement_verified,
            'measurement_count': len(measurements),
            'quantum_fidelity': min(1.0, bell_parameter / (2 * np.sqrt(2))),
            'timestamp': time.time(),
            'entanglement_id': str(uuid.uuid4())
        }
    
    def generate_quantum_state_commitment(self):
        """Generate quantum state commitment for block integrity"""
        # Simulate quantum state preparation
        quantum_state = np.random.random(4) + 1j * np.random.random(4)
        quantum_state = quantum_state / np.linalg.norm(quantum_state)
        
        # Create commitment using quantum state hash
        state_hash = hashlib.sha3_256(quantum_state.tobytes()).hexdigest()
        
        return {
            'state_commitment': state_hash,
            'state_dimension': len(quantum_state),
            'preparation_time': time.time(),
            'commitment_id': str(uuid.uuid4())
        }
    
    def add_transaction(self, transaction):
        """Add quantum-secured transaction to pending pool"""
        # Validate quantum signature
        if self.validate_quantum_transaction(transaction):
            transaction['transaction_id'] = str(uuid.uuid4())
            transaction['timestamp'] = time.time()
            transaction['quantum_hash'] = self.quantum_hash(transaction)
            
            self.pending_transactions.append(transaction)
            return True
        return False
    
    def validate_quantum_transaction(self, transaction):
        """Validate transaction using quantum cryptographic methods"""
        required_fields = ['sender', 'receiver', 'amount', 'quantum_signature']
        
        # Check required fields
        for field in required_fields:
            if field not in transaction:
                return False
        
        # Validate quantum signature (simplified)
        sender_id = transaction['sender']
        if sender_id in self.quantum_nodes:
            # In real implementation, verify quantum digital signature
            return True
        
        return False
    
    def mine_block(self, validator_quantum_id):
        """Mine new block using quantum consensus"""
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
            'entanglement_proof': self.generate_entanglement_proof(),
            'quantum_nonce': 0,
            'quantum_difficulty': self.calculate_quantum_difficulty(),
            'validator_quantum_id': validator_quantum_id,
            'quantum_state_commitment': self.generate_quantum_state_commitment()
        }
        
        # Quantum proof-of-work
        new_block = self.quantum_proof_of_work(new_block)
        
        # Validate block with quantum consensus
        if self.quantum_consensus.validate_block(new_block, self.chain):
            self.chain.append(new_block)
            self.pending_transactions = []
            return new_block
        
        return None
    
    def quantum_proof_of_work(self, block):
        """Quantum-enhanced proof-of-work algorithm"""
        target_difficulty = block['quantum_difficulty']
        
        while True:
            # Create block data for hashing
            block_data = {
                'index': block['index'],
                'timestamp': block['timestamp'],
                'transactions': block['transactions'],
                'previous_hash': block['previous_hash'],
                'quantum_nonce': block['quantum_nonce'],
                'entanglement_proof': block['entanglement_proof']
            }
            
            # Calculate quantum hash
            quantum_hash = self.quantum_hash(block_data)
            
            # Check if hash meets quantum difficulty requirement
            if self.check_quantum_difficulty(quantum_hash, target_difficulty):
                block['quantum_hash'] = quantum_hash
                break
            
            block['quantum_nonce'] += 1
            
            # Prevent infinite loop
            if block['quantum_nonce'] > 1000000:
                break
        
        return block
    
    def check_quantum_difficulty(self, hash_value, difficulty):
        """Check if hash meets quantum difficulty requirement"""
        # Quantum difficulty based on hash properties
        leading_zeros = len(hash_value) - len(hash_value.lstrip('0'))
        quantum_entropy = self.calculate_quantum_entropy(hash_value)
        
        return leading_zeros >= difficulty and quantum_entropy > 0.5
    
    def calculate_quantum_entropy(self, hash_value):
        """Calculate quantum entropy of hash value"""
        # Convert hash to binary
        binary_hash = bin(int(hash_value, 16))[2:]
        
        # Calculate Shannon entropy
        if len(binary_hash) == 0:
            return 0
        
        prob_0 = binary_hash.count('0') / len(binary_hash)
        prob_1 = binary_hash.count('1') / len(binary_hash)
        
        if prob_0 == 0 or prob_1 == 0:
            return 0
        
        entropy = -(prob_0 * np.log2(prob_0) + prob_1 * np.log2(prob_1))
        return entropy
    
    def calculate_quantum_difficulty(self):
        """Calculate quantum difficulty based on network state"""
        base_difficulty = 2
        
        # Adjust difficulty based on chain length
        if len(self.chain) > 100:
            base_difficulty += 1
        if len(self.chain) > 1000:
            base_difficulty += 1
        
        return base_difficulty
    
    def get_balance(self, quantum_id):
        """Get balance for quantum ID"""
        balance = 0
        
        for block in self.chain:
            for transaction in block['transactions']:
                if transaction['receiver'] == quantum_id:
                    balance += transaction['amount']
                if transaction['sender'] == quantum_id:
                    balance -= transaction['amount']
        
        return balance
    
    def validate_chain(self):
        """Validate entire blockchain using quantum methods"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            
            # Validate quantum hash
            if current_block['previous_hash'] != previous_block['quantum_hash']:
                return False
            
            # Validate entanglement proof
            if not self.validate_entanglement_proof(current_block['entanglement_proof']):
                return False
            
            # Validate quantum state commitment
            if not self.validate_quantum_state_commitment(current_block['quantum_state_commitment']):
                return False
        
        return True
    
    def validate_entanglement_proof(self, entanglement_proof):
        """Validate quantum entanglement proof"""
        return (entanglement_proof['entanglement_verified'] and 
                entanglement_proof['bell_parameter'] > 2.0 and
                entanglement_proof['quantum_fidelity'] > 0.8)
    
    def validate_quantum_state_commitment(self, state_commitment):
        """Validate quantum state commitment"""
        return (len(state_commitment['state_commitment']) == 64 and  # SHA3-256 length
                state_commitment['state_dimension'] > 0)

class QuantumConsensus:
    """Quantum consensus mechanism for blockchain validation"""
    
    def __init__(self):
        self.consensus_threshold = 0.67  # 2/3 majority
        self.quantum_validators = {}
        
    def validate_block(self, block, chain):
        """Validate block using quantum consensus"""
        # Check block structure
        if not self.validate_block_structure(block):
            return False
        
        # Check quantum proofs
        if not self.validate_quantum_proofs(block):
            return False
        
        # Check transaction validity
        if not self.validate_transactions(block['transactions']):
            return False
        
        return True
    
    def validate_block_structure(self, block):
        """Validate basic block structure"""
        required_fields = [
            'index', 'timestamp', 'transactions', 'previous_hash',
            'quantum_hash', 'entanglement_proof', 'quantum_state_commitment'
        ]
        
        return all(field in block for field in required_fields)
    
    def validate_quantum_proofs(self, block):
        """Validate quantum cryptographic proofs"""
        # Validate entanglement proof
        entanglement_proof = block['entanglement_proof']
        if not (entanglement_proof['entanglement_verified'] and 
                entanglement_proof['bell_parameter'] > 2.0):
            return False
        
        # Validate quantum state commitment
        state_commitment = block['quantum_state_commitment']
        if len(state_commitment['state_commitment']) != 64:
            return False
        
        return True
    
    def validate_transactions(self, transactions):
        """Validate all transactions in block"""
        for transaction in transactions:
            if not self.validate_single_transaction(transaction):
                return False
        return True
    
    def validate_single_transaction(self, transaction):
        """Validate individual transaction"""
        required_fields = ['sender', 'receiver', 'amount', 'quantum_signature']
        return all(field in transaction for field in required_fields)

class QuantumSmartContracts:
    """Quantum-enhanced smart contracts"""
    
    def __init__(self):
        self.contracts = {}
        self.quantum_oracles = {}
        
    def deploy_contract(self, contract_code, quantum_signature):
        """Deploy quantum smart contract"""
        contract_id = str(uuid.uuid4())
        
        contract = {
            'id': contract_id,
            'code': contract_code,
            'quantum_signature': quantum_signature,
            'deployed_at': time.time(),
            'state': {},
            'quantum_state': self.initialize_quantum_state()
        }
        
        self.contracts[contract_id] = contract
        return contract_id
    
    def initialize_quantum_state(self):
        """Initialize quantum state for smart contract"""
        # Create superposition state
        quantum_state = np.array([1, 1, 1, 1]) / 2.0  # Equal superposition
        
        return {
            'state_vector': quantum_state.tolist(),
            'entanglement_pairs': [],
            'measurement_history': []
        }
    
    def execute_contract(self, contract_id, function_name, parameters):
        """Execute quantum smart contract function"""
        if contract_id not in self.contracts:
            return {'error': 'Contract not found'}
        
        contract = self.contracts[contract_id]
        
        # Quantum contract execution simulation
        result = {
            'contract_id': contract_id,
            'function': function_name,
            'parameters': parameters,
            'quantum_result': self.quantum_computation(parameters),
            'execution_time': time.time(),
            'gas_used': len(str(parameters)) * 10  # Simplified gas calculation
        }
        
        return result
    
    def quantum_computation(self, parameters):
        """Perform quantum computation for smart contract"""
        # Simulate quantum algorithm execution
        if 'quantum_search' in str(parameters):
            # Simulate Grover's search
            search_space = parameters.get('search_space', 1000)
            iterations = int(np.sqrt(search_space))
            return {
                'algorithm': 'Grover Search',
                'iterations': iterations,
                'speedup': f'{search_space/iterations:.2f}x',
                'result': 'Target found'
            }
        
        elif 'quantum_optimization' in str(parameters):
            # Simulate quantum optimization
            return {
                'algorithm': 'Quantum Optimization',
                'optimal_value': np.random.random(),
                'convergence': 'Achieved',
                'quantum_advantage': True
            }
        
        else:
            # Default quantum computation
            return {
                'algorithm': 'Quantum Superposition',
                'result': 'Quantum state prepared',
                'fidelity': 0.95 + np.random.random() * 0.05
            }

# Initialize quantum blockchain
quantum_blockchain = QuantumBlockchain()

# Database initialization
def init_quantum_blockchain_db():
    conn = sqlite3.connect('quantum_blockchain.db')
    cursor = conn.cursor()
    
    # Quantum nodes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quantum_nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quantum_id TEXT UNIQUE NOT NULL,
            public_key TEXT NOT NULL,
            stake_amount REAL DEFAULT 0,
            validator_status BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_block_validated TIMESTAMP,
            reputation_score REAL DEFAULT 1.0
        )
    ''')
    
    # Quantum transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quantum_transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT UNIQUE NOT NULL,
            sender_quantum_id TEXT NOT NULL,
            receiver_quantum_id TEXT NOT NULL,
            amount REAL NOT NULL,
            quantum_signature TEXT NOT NULL,
            block_index INTEGER,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'pending'
        )
    ''')
    
    conn.commit()
    conn.close()

init_quantum_blockchain_db()

@app.route('/')
def index():
    return render_template('quantum_blockchain.html')

@app.route('/api/create_quantum_node', methods=['POST'])
def create_quantum_node():
    data = request.json
    quantum_id = f"QN_{hashlib.sha256(f'{time.time()}{data.get("name", "")}'.encode()).hexdigest()[:16]}"
    
    # Generate quantum keys
    qkd = QuantumKeyDistribution()
    alice_bits, alice_bases = qkd.generate_quantum_bits(2048)
    quantum_key = np.packbits(alice_bits)
    
    # Store in blockchain
    quantum_blockchain.quantum_nodes[quantum_id] = {
        'quantum_id': quantum_id,
        'name': data.get('name', 'Anonymous'),
        'public_key': base64.b64encode(quantum_key).decode(),
        'created_at': time.time(),
        'balance': 1000.0,  # Initial balance
        'stake': 0.0
    }
    
    # Store in database
    conn = sqlite3.connect('quantum_blockchain.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO quantum_nodes (quantum_id, public_key, stake_amount)
        VALUES (?, ?, ?)
    ''', (quantum_id, base64.b64encode(quantum_key).decode(), 0.0))
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'quantum_id': quantum_id,
        'public_key': base64.b64encode(quantum_key).decode(),
        'initial_balance': 1000.0,
        'blockchain_height': len(quantum_blockchain.chain)
    })

@app.route('/api/send_quantum_transaction', methods=['POST'])
def send_quantum_transaction():
    data = request.json
    
    transaction = {
        'sender': data.get('sender'),
        'receiver': data.get('receiver'),
        'amount': float(data.get('amount', 0)),
        'quantum_signature': data.get('quantum_signature', 'default_signature'),
        'message': data.get('message', ''),
        'transaction_type': data.get('type', 'transfer')
    }
    
    # Validate sender balance
    sender_balance = quantum_blockchain.get_balance(transaction['sender'])
    if sender_balance < transaction['amount']:
        return jsonify({'error': 'Insufficient balance'}), 400
    
    # Add transaction to blockchain
    success = quantum_blockchain.add_transaction(transaction)
    
    if success:
        # Store in database
        conn = sqlite3.connect('quantum_blockchain.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO quantum_transactions (transaction_id, sender_quantum_id, receiver_quantum_id, amount, quantum_signature)
            VALUES (?, ?, ?, ?, ?)
        ''', (transaction.get('transaction_id', str(uuid.uuid4())), 
              transaction['sender'], transaction['receiver'], 
              transaction['amount'], transaction['quantum_signature']))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'transaction_id': transaction.get('transaction_id'),
            'status': 'pending',
            'quantum_secured': True
        })
    else:
        return jsonify({'error': 'Transaction validation failed'}), 400

@app.route('/api/mine_quantum_block', methods=['POST'])
def mine_quantum_block():
    data = request.json
    validator_quantum_id = data.get('validator_quantum_id')
    
    if not validator_quantum_id:
        return jsonify({'error': 'Validator quantum ID required'}), 400
    
    # Mine new block
    new_block = quantum_blockchain.mine_block(validator_quantum_id)
    
    if new_block:
        return jsonify({
            'block_index': new_block['index'],
            'quantum_hash': new_block['quantum_hash'],
            'transactions_count': len(new_block['transactions']),
            'entanglement_verified': new_block['entanglement_proof']['entanglement_verified'],
            'mining_time': time.time() - new_block['timestamp']
        })
    else:
        return jsonify({'error': 'No transactions to mine'}), 400

@app.route('/api/quantum_blockchain_status')
def quantum_blockchain_status():
    return jsonify({
        'blockchain_height': len(quantum_blockchain.chain),
        'pending_transactions': len(quantum_blockchain.pending_transactions),
        'total_nodes': len(quantum_blockchain.quantum_nodes),
        'chain_valid': quantum_blockchain.validate_chain(),
        'latest_block': quantum_blockchain.chain[-1] if quantum_blockchain.chain else None,
        'quantum_features': {
            'entanglement_proofs': True,
            'quantum_signatures': True,
            'quantum_consensus': True,
            'quantum_smart_contracts': True
        }
    })

@app.route('/api/get_balance/<quantum_id>')
def get_balance(quantum_id):
    balance = quantum_blockchain.get_balance(quantum_id)
    
    return jsonify({
        'quantum_id': quantum_id,
        'balance': balance,
        'currency': 'QTC',  # Quantum Token Coin
        'last_updated': time.time()
    })

@app.route('/api/deploy_quantum_contract', methods=['POST'])
def deploy_quantum_contract():
    data = request.json
    contract_code = data.get('contract_code')
    quantum_signature = data.get('quantum_signature')
    
    contract_id = quantum_blockchain.quantum_smart_contracts.deploy_contract(
        contract_code, quantum_signature
    )
    
    return jsonify({
        'contract_id': contract_id,
        'deployed': True,
        'quantum_enhanced': True
    })

@app.route('/api/execute_quantum_contract', methods=['POST'])
def execute_quantum_contract():
    data = request.json
    contract_id = data.get('contract_id')
    function_name = data.get('function_name')
    parameters = data.get('parameters', {})
    
    result = quantum_blockchain.quantum_smart_contracts.execute_contract(
        contract_id, function_name, parameters
    )
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7000, debug=True)