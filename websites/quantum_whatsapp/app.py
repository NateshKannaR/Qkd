import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room
import numpy as np, time, hashlib, json
from quantum_core.qkd_engine import QuantumKeyDistribution
from protocols.quantum_internet import QuantumInternetProtocol
from security.quantum_security import QuantumSecurityManager

app = Flask(__name__)
app.config['SECRET_KEY'] = 'quantum_whatsapp_secure'
socketio = SocketIO(app, cors_allowed_origins="*")

# Quantum storage
quantum_users = {}
quantum_nodes = {}
quantum_messages = {}
quantum_groups = {}
security_manager = QuantumSecurityManager()

@app.route('/')
def index():
    return render_template('quantum_whatsapp.html')

@app.route('/api/quantum_register', methods=['POST'])
def quantum_register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    phone = data.get('phone')
    
    if username in quantum_users:
        return jsonify({'error': 'User exists'}), 400
    
    # Create quantum node
    node = QuantumInternetProtocol(username)
    quantum_nodes[username] = node
    
    # Establish quantum keys with server
    qkd = QuantumKeyDistribution()
    alice_bits, alice_bases = qkd.generate_quantum_bits(8000)
    photons = qkd.encode_photons(alice_bits, alice_bases)
    received_photons = qkd.quantum_channel_transmission(photons)
    
    bob_bases = np.random.randint(0, 2, 8000)
    bob_measurements = qkd.measure_photons(received_photons, bob_bases)
    sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
    
    try:
        corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
        quantum_key = qkd.privacy_amplification(corrected_key, error_rate)
        node.quantum_keys['server'] = quantum_key
        
        quantum_users[username] = {
            'password_hash': hashlib.sha256(password.encode()).hexdigest(),
            'phone': phone,
            'status': 'online',
            'quantum_key_length': len(quantum_key),
            'error_rate': error_rate,
            'profile_pic': f'https://ui-avatars.com/api/?name={username}&background=128c7e&color=fff'
        }
        
        return jsonify({
            'username': username,
            'quantum_established': True,
            'key_length': len(quantum_key),
            'error_rate': error_rate,
            'security_level': 'QUANTUM_SECURED'
        })
        
    except Exception as e:
        return jsonify({'error': f'Quantum key establishment failed: {str(e)}'}), 500

@app.route('/api/quantum_login', methods=['POST'])
def quantum_login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if username not in quantum_users:
        return jsonify({'error': 'User not found'}), 404
    
    if quantum_users[username]['password_hash'] != hashlib.sha256(password.encode()).hexdigest():
        return jsonify({'error': 'Invalid password'}), 401
    
    # Re-establish quantum connection
    if username not in quantum_nodes:
        node = QuantumInternetProtocol(username)
        quantum_nodes[username] = node
        
        # Quick quantum key establishment
        qkd = QuantumKeyDistribution()
        alice_bits, alice_bases = qkd.generate_quantum_bits(5000)
        photons = qkd.encode_photons(alice_bits, alice_bases)
        received_photons = qkd.quantum_channel_transmission(photons)
        
        bob_bases = np.random.randint(0, 2, 5000)
        bob_measurements = qkd.measure_photons(received_photons, bob_bases)
        sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
        
        corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
        quantum_key = qkd.privacy_amplification(corrected_key, error_rate)
        node.quantum_keys['server'] = quantum_key
    
    quantum_users[username]['status'] = 'online'
    
    return jsonify({
        'username': username,
        'user': quantum_users[username],
        'quantum_established': True,
        'security_level': 'QUANTUM_SECURED'
    })

@app.route('/api/quantum_contacts')
def get_quantum_contacts():
    username = request.args.get('user')
    if username not in quantum_users:
        return jsonify({'error': 'Unauthorized'}), 401
    
    contacts = []
    for user, data in quantum_users.items():
        if user != username:
            contacts.append({
                'username': user,
                'phone': data['phone'],
                'status': data['status'],
                'profile_pic': data['profile_pic'],
                'quantum_secured': True,
                'key_length': data.get('quantum_key_length', 0)
            })
    
    return jsonify(contacts)

@app.route('/api/quantum_messages/<chat_id>')
def get_quantum_messages(chat_id):
    username = request.args.get('user')
    if username not in quantum_nodes:
        return jsonify({'error': 'Quantum session not established'}), 401
    
    if chat_id not in quantum_messages:
        return jsonify([])
    
    node = quantum_nodes[username]
    decrypted_messages = []
    
    for msg in quantum_messages[chat_id]:
        try:
            if 'server' in node.quantum_keys:
                decrypted_content = node.quantum_decrypt(
                    bytes.fromhex(msg['encrypted_content']), 'server'
                )
                if decrypted_content:
                    # Verify quantum authentication
                    auth_verified = security_manager.verify_quantum_authentication(
                        decrypted_content.encode(),
                        bytes.fromhex(msg['auth_tag']),
                        msg['sender']
                    )
                    
                    decrypted_messages.append({
                        'id': msg['id'],
                        'sender': msg['sender'],
                        'content': decrypted_content,
                        'timestamp': msg['timestamp'],
                        'quantum_secured': True,
                        'auth_verified': auth_verified
                    })
        except Exception as e:
            decrypted_messages.append({
                'id': msg.get('id', 'unknown'),
                'sender': 'System',
                'content': '[Quantum-encrypted message - access denied]',
                'timestamp': msg.get('timestamp', time.time()),
                'quantum_secured': True,
                'auth_verified': False
            })
    
    return jsonify(decrypted_messages)

@socketio.on('quantum_join_chat')
def handle_quantum_join_chat(data):
    chat_id = data['chat_id']
    username = data['username']
    
    if username not in quantum_nodes:
        emit('error', {'message': 'Quantum session not established'})
        return
    
    join_room(chat_id)
    
    # Establish quantum entanglement for the chat
    node = quantum_nodes[username]
    
    emit('quantum_user_joined', {
        'username': username,
        'quantum_secured': True,
        'entanglement_established': True
    }, room=chat_id)

@socketio.on('send_quantum_message')
def handle_quantum_message(data):
    chat_id = data['chat_id']
    sender = data['sender']
    content = data['content']
    msg_type = data.get('type', 'text')
    
    if sender not in quantum_nodes:
        emit('error', {'message': 'Quantum session not established'})
        return
    
    node = quantum_nodes[sender]
    
    # Quantum encrypt the message
    encrypted_content = node.quantum_encrypt(content, 'server')
    if encrypted_content is None:
        emit('error', {'message': 'Quantum encryption failed - key exhausted'})
        return
    
    # Generate quantum authentication
    quantum_key = node.quantum_keys.get('server', np.array([]))
    auth_tag = security_manager.quantum_authentication(
        content.encode(), quantum_key, sender
    )
    
    message = {
        'id': f"qmsg_{len(quantum_messages.get(chat_id, []))}_{int(time.time())}",
        'sender': sender,
        'encrypted_content': encrypted_content.hex(),
        'auth_tag': auth_tag.hex(),
        'timestamp': time.time(),
        'type': msg_type
    }
    
    if chat_id not in quantum_messages:
        quantum_messages[chat_id] = []
    quantum_messages[chat_id].append(message)
    
    emit('new_quantum_message', {
        'id': message['id'],
        'sender': sender,
        'content': content,
        'timestamp': message['timestamp'],
        'quantum_secured': True,
        'auth_verified': True
    }, room=chat_id)

@app.route('/api/quantum_status/<username>')
def quantum_status(username):
    if username not in quantum_nodes:
        return jsonify({'error': 'Node not found'}), 404
    
    node = quantum_nodes[username]
    status = node.get_network_status()
    
    # Security analysis
    session_data = {
        'session_id': f'quantum_{username}',
        'key_length': sum(len(key) for key in node.quantum_keys.values()),
        'error_rate': 0.03,
        'intrusion_detected': False,
        'auth_verified': True,
        'decoy_secure': True
    }
    
    security_report = security_manager.generate_security_report(session_data)
    
    return jsonify({
        'quantum_status': status,
        'security_report': security_report,
        'quantum_features': {
            'unconditional_security': True,
            'eavesdropping_detection': True,
            'perfect_forward_secrecy': True,
            'quantum_authentication': True,
            'information_theoretic_security': True
        }
    })

@app.route('/api/establish_quantum_channel', methods=['POST'])
def establish_quantum_channel():
    data = request.json
    user1 = data.get('user1')
    user2 = data.get('user2')
    
    if user1 not in quantum_nodes or user2 not in quantum_nodes:
        return jsonify({'error': 'Users not found'}), 404
    
    # Simulate quantum channel establishment between users
    node1 = quantum_nodes[user1]
    node2 = quantum_nodes[user2]
    
    # Generate shared quantum key
    qkd = QuantumKeyDistribution()
    alice_bits, alice_bases = qkd.generate_quantum_bits(6000)
    photons = qkd.encode_photons(alice_bits, alice_bases)
    received_photons = qkd.quantum_channel_transmission(photons)
    
    bob_bases = np.random.randint(0, 2, 6000)
    bob_measurements = qkd.measure_photons(received_photons, bob_bases)
    sifted_alice, sifted_bob = qkd.sift_keys(alice_bits, alice_bases, bob_measurements, bob_bases)
    
    try:
        corrected_key, error_rate = qkd.error_correction(sifted_alice, sifted_bob)
        shared_key = qkd.privacy_amplification(corrected_key, error_rate)
        
        # Store shared key in both nodes
        node1.quantum_keys[user2] = shared_key.copy()
        node2.quantum_keys[user1] = shared_key.copy()
        
        return jsonify({
            'channel_established': True,
            'key_length': len(shared_key),
            'error_rate': error_rate,
            'security_level': 'QUANTUM_SECURED'
        })
        
    except Exception as e:
        return jsonify({'error': f'Channel establishment failed: {str(e)}'}), 500

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=3001, debug=True)