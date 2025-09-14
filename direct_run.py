#!/usr/bin/env python3
"""
Direct runner for traditional WhatsApp
"""

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room
import base64, json, time, hashlib
from cryptography.fernet import Fernet

app = Flask(__name__, template_folder='websites/traditional_whatsapp/templates')
app.config['SECRET_KEY'] = 'whatsapp_clone_key_123'
socketio = SocketIO(app, cors_allowed_origins="*")

# Storage
users = {}
messages = {}
user_sessions = {}

# Weak encryption for demo
ENCRYPTION_KEY = Fernet.generate_key()
cipher = Fernet(ENCRYPTION_KEY)

@app.route('/')
def index():
    return render_template('whatsapp.html')

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    phone = data.get('phone', '123-456-7890')
    
    if username in users:
        return jsonify({'error': 'User exists'}), 400
    
    users[username] = {
        'password': hashlib.md5(password.encode()).hexdigest(),
        'phone': phone,
        'status': 'online',
        'last_seen': time.time(),
        'profile_pic': f'https://ui-avatars.com/api/?name={username}&background=25d366&color=fff'
    }
    
    session_id = f"session_{len(user_sessions)}_{int(time.time())}"
    user_sessions[session_id] = {'username': username, 'login_time': time.time()}
    
    return jsonify({
        'session_id': session_id,
        'user': users[username],
        'encryption_key': ENCRYPTION_KEY.decode()
    })

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if username not in users:
        return jsonify({'error': 'User not found'}), 404
    
    if users[username]['password'] != hashlib.md5(password.encode()).hexdigest():
        return jsonify({'error': 'Invalid password'}), 401
    
    users[username]['status'] = 'online'
    users[username]['last_seen'] = time.time()
    
    session_id = f"session_{len(user_sessions)}_{int(time.time())}"
    user_sessions[session_id] = {'username': username, 'login_time': time.time()}
    
    return jsonify({
        'session_id': session_id,
        'user': users[username],
        'encryption_key': ENCRYPTION_KEY.decode()
    })

@app.route('/api/contacts')
def get_contacts():
    username = request.args.get('user')
    if username not in users:
        return jsonify({'error': 'Unauthorized'}), 401
    
    contacts = []
    for user, data in users.items():
        if user != username:
            contacts.append({
                'username': user,
                'phone': data['phone'],
                'status': data['status'],
                'last_seen': data['last_seen'],
                'profile_pic': data['profile_pic']
            })
    
    return jsonify(contacts)

@app.route('/api/messages/<chat_id>')
def get_messages(chat_id):
    if chat_id not in messages:
        return jsonify([])
    
    decrypted_messages = []
    for msg in messages[chat_id]:
        try:
            content = cipher.decrypt(msg['encrypted_content'].encode()).decode()
            decrypted_messages.append({
                'id': msg['id'],
                'sender': msg['sender'],
                'content': content,
                'timestamp': msg['timestamp'],
                'status': msg.get('status', 'sent')
            })
        except:
            decrypted_messages.append(msg)
    
    return jsonify(decrypted_messages)

@socketio.on('join_chat')
def handle_join_chat(data):
    chat_id = data['chat_id']
    username = data['username']
    join_room(chat_id)
    emit('user_joined', {'username': username}, room=chat_id)

@socketio.on('send_message')
def handle_send_message(data):
    chat_id = data['chat_id']
    sender = data['sender']
    content = data['content']
    
    encrypted_content = cipher.encrypt(content.encode()).decode()
    
    message = {
        'id': f"msg_{len(messages.get(chat_id, []))}_{int(time.time())}",
        'sender': sender,
        'encrypted_content': encrypted_content,
        'timestamp': time.time(),
        'status': 'sent'
    }
    
    if chat_id not in messages:
        messages[chat_id] = []
    messages[chat_id].append(message)
    
    emit('new_message', {
        'id': message['id'],
        'sender': sender,
        'content': content,
        'timestamp': message['timestamp'],
        'status': 'delivered'
    }, room=chat_id)

@app.route('/api/debug/all_data')
def debug_all_data():
    return jsonify({
        'users': users,
        'messages': messages,
        'sessions': user_sessions,
        'encryption_key': ENCRYPTION_KEY.decode()
    })

if __name__ == '__main__':
    print("Starting Traditional WhatsApp Demo")
    print("URL: http://localhost:3000")
    print("This app has intentional security vulnerabilities for demonstration")
    socketio.run(app, host='127.0.0.1', port=3000, debug=False)