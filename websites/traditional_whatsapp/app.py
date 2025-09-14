from flask import Flask, render_template, request, jsonify, session
from flask_socketio import SocketIO, emit, join_room, leave_room
import base64, json, time, hashlib, os
from cryptography.fernet import Fernet
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'whatsapp_clone_key_123'
socketio = SocketIO(app, cors_allowed_origins="*")

# Storage
users = {}
chats = {}
groups = {}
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
    phone = data.get('phone')
    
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
    username = request.args.get('user')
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
                'message_type': msg.get('type', 'text'),
                'status': msg.get('status', 'sent')
            })
        except:
            decrypted_messages.append(msg)
    
    return jsonify(decrypted_messages)

@app.route('/api/create_group', methods=['POST'])
def create_group():
    data = request.json
    group_name = data.get('name')
    creator = data.get('creator')
    members = data.get('members', [])
    
    group_id = f"group_{len(groups)}_{int(time.time())}"
    groups[group_id] = {
        'name': group_name,
        'creator': creator,
        'members': members + [creator],
        'created_at': time.time(),
        'description': data.get('description', ''),
        'profile_pic': f'https://ui-avatars.com/api/?name={group_name}&background=128c7e&color=fff'
    }
    
    messages[group_id] = []
    return jsonify({'group_id': group_id, 'group': groups[group_id]})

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
    msg_type = data.get('type', 'text')
    
    encrypted_content = cipher.encrypt(content.encode()).decode()
    
    message = {
        'id': f"msg_{len(messages.get(chat_id, []))}_{int(time.time())}",
        'sender': sender,
        'encrypted_content': encrypted_content,
        'timestamp': time.time(),
        'type': msg_type,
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
        'type': msg_type,
        'status': 'delivered'
    }, room=chat_id)

@socketio.on('typing')
def handle_typing(data):
    emit('user_typing', data, room=data['chat_id'], include_self=False)

@socketio.on('stop_typing')
def handle_stop_typing(data):
    emit('user_stop_typing', data, room=data['chat_id'], include_self=False)

@app.route('/api/debug/all_data')  # Vulnerable endpoint
def debug_all_data():
    return jsonify({
        'users': users,
        'messages': messages,
        'groups': groups,
        'sessions': user_sessions,
        'encryption_key': ENCRYPTION_KEY.decode()
    })

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=3000, debug=True)