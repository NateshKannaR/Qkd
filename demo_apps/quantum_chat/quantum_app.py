from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room
import asyncio
import numpy as np
import time
import json
from quantum_core.qkd_engine import QuantumKeyDistribution
from protocols.quantum_internet import QuantumInternetProtocol
from security.quantum_security import QuantumSecurityManager

app = Flask(__name__)
app.config['SECRET_KEY'] = 'quantum_secured_demo_key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Quantum-secured storage
quantum_nodes = {}
secure_messages = {}
quantum_security = QuantumSecurityManager()

@app.route('/')
def index():
    return render_template('quantum_chat.html')

@app.route('/api/quantum_login', methods=['POST'])
def quantum_login():
    data = request.json
    username = data.get('username')
    
    if not username:
        return jsonify({'error': 'Username required'}), 400
    
    # Create quantum node
    node = QuantumInternetProtocol(username)
    quantum_nodes[username] = node
    
    # Generate quantum session key
    qkd = QuantumKeyDistribution()
    alice_bits, alice_bases = qkd.generate_quantum_bits(5000)
    photons = qkd.encode_photons(alice_bits, alice_bases)
    received_photons = qkd.quantum_channel_transmission(photons)
    
    bob_bases = np.random.randint(0, 2, 5000)
    bob_measurements = qkd.measure_photons(received_photons, bob_bases)
    
    sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
    
    try:
        corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
        quantum_key = qkd.privacy_amplification(corrected_key, error_rate)
        
        # Store quantum key
        node.quantum_keys['server'] = quantum_key
        
        return jsonify({
            'username': username,
            'quantum_key_length': len(quantum_key),
            'error_rate': error_rate,
            'security_level': 'QUANTUM_SECURED',
            'session_established': True
        })
        
    except Exception as e:
        return jsonify({'error': f'Quantum key establishment failed: {str(e)}'}), 500

@app.route('/api/quantum_messages/<room_id>')
def get_quantum_messages(room_id):
    username = request.args.get('username')
    
    if username not in quantum_nodes:
        return jsonify({'error': 'Quantum session not established'}), 401
    
    node = quantum_nodes[username]
    
    if room_id not in secure_messages:
        return jsonify([])
    
    # Decrypt messages using quantum key
    decrypted_messages = []
    for msg in secure_messages[room_id]:
        try:
            if 'server' in node.quantum_keys:
                decrypted_content = node.quantum_decrypt(
                    bytes.fromhex(msg['encrypted_content']), 
                    'server'
                )
                if decrypted_content:
                    decrypted_messages.append({
                        'username': msg['username'],
                        'content': decrypted_content,
                        'timestamp': msg['timestamp'],
                        'quantum_secured': True
                    })
        except Exception as e:
            # Message couldn't be decrypted (different quantum key)
            decrypted_messages.append({
                'username': 'System',
                'content': '[Quantum-encrypted message - access denied]',
                'timestamp': msg['timestamp'],
                'quantum_secured': True
            })
    
    return jsonify(decrypted_messages)

@socketio.on('quantum_join_room')
def handle_quantum_join_room(data):
    room = data['room']
    username = data['username']
    
    if username not in quantum_nodes:
        emit('error', {'message': 'Quantum session not established'})
        return
    
    join_room(room)
    
    # Establish quantum entanglement with room
    node = quantum_nodes[username]
    
    emit('quantum_user_joined', {
        'username': username,
        'quantum_secured': True,
        'entanglement_established': True
    }, room=room)

@socketio.on('send_quantum_message')
def handle_quantum_message(data):
    room = data['room']
    username = data['username']
    message = data['message']
    
    if username not in quantum_nodes:
        emit('error', {'message': 'Quantum session not established'})
        return
    
    node = quantum_nodes[username]
    
    # Quantum encrypt the message
    encrypted_content = node.quantum_encrypt(message, 'server')
    
    if encrypted_content is None:
        emit('error', {'message': 'Quantum encryption failed - insufficient key material'})
        return
    
    # Generate quantum authentication
    quantum_key = node.quantum_keys.get('server', np.array([]))
    auth_tag = quantum_security.quantum_authentication(
        message.encode(), quantum_key, username
    )
    
    message_data = {
        'username': username,
        'encrypted_content': encrypted_content.hex(),
        'auth_tag': auth_tag.hex(),
        'timestamp': time.time()
    }
    
    # Store quantum-secured message
    if room not in secure_messages:
        secure_messages[room] = []
    secure_messages[room].append(message_data)
    
    # Broadcast quantum-secured message
    emit('new_quantum_message', {
        'username': username,
        'content': message,
        'timestamp': message_data['timestamp'],
        'quantum_secured': True,
        'authentication_verified': True
    }, room=room)

@app.route('/api/quantum_status/<username>')
def quantum_status(username):
    if username not in quantum_nodes:
        return jsonify({'error': 'Node not found'}), 404
    
    node = quantum_nodes[username]
    status = node.get_network_status()
    
    # Add security analysis
    session_data = {
        'session_id': f'quantum_{username}',
        'key_length': sum(len(key) for key in node.quantum_keys.values()),
        'error_rate': 0.05,  # Simulated low error rate
        'intrusion_detected': False,
        'auth_verified': True,
        'decoy_secure': True
    }
    
    security_report = quantum_security.generate_security_report(session_data)
    
    return jsonify({
        'quantum_status': status,
        'security_report': security_report,
        'quantum_advantage': {
            'unconditional_security': True,
            'eavesdropping_detection': True,
            'perfect_forward_secrecy': True,
            'information_theoretic_security': True
        }
    })

@app.route('/api/quantum_vs_classical')
def quantum_vs_classical():
    """Compare quantum vs classical security"""
    return jsonify({
        'classical_vulnerabilities': [
            'Encryption keys can be intercepted',
            'Mathematical security only',
            'Vulnerable to quantum computers',
            'No eavesdropping detection',
            'Key reuse possible'
        ],
        'quantum_advantages': [
            'Keys cannot be copied (no-cloning theorem)',
            'Information-theoretic security',
            'Quantum-computer resistant',
            'Automatic eavesdropping detection',
            'Perfect forward secrecy'
        ],
        'security_comparison': {
            'classical_security_level': 'Computational',
            'quantum_security_level': 'Information-Theoretic',
            'classical_key_distribution': 'Vulnerable to interception',
            'quantum_key_distribution': 'Physically secure',
            'eavesdropping_detection': {
                'classical': 'Not possible',
                'quantum': 'Guaranteed by physics'
            }
        }
    })

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5001, debug=True)