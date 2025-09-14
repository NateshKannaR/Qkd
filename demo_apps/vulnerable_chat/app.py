from flask import Flask, render_template, request, jsonify, session
from flask_socketio import SocketIO, emit, join_room, leave_room
import base64
import json
import time
from cryptography.fernet import Fernet
import secrets

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vulnerable_demo_key_123'  # Weak key for demo
socketio = SocketIO(app, cors_allowed_origins="*")

# Vulnerable storage - in production this would be a database
chat_messages = {}
user_sessions = {}
encryption_keys = {}

# Weak encryption key (for demonstration)
DEMO_KEY = base64.urlsafe_b64encode(b'this_is_a_weak_32_byte_key_demo!')
cipher = Fernet(DEMO_KEY)

@app.route('/')
def index():
    return render_template('chat.html')

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    
    if not username:
        return jsonify({'error': 'Username required'}), 400
    
    # Generate session (vulnerable - predictable)
    session_id = f"session_{len(user_sessions)}_{int(time.time())}"
    user_sessions[session_id] = {
        'username': username,
        'login_time': time.time()
    }
    
    return jsonify({
        'session_id': session_id,
        'username': username,
        'encryption_key': DEMO_KEY.decode()  # Exposed for demo
    })

@app.route('/api/messages/<room_id>')
def get_messages(room_id):
    if room_id not in chat_messages:
        return jsonify([])
    
    # Return encrypted messages (vulnerable - key exposed)
    messages = []
    for msg in chat_messages[room_id]:
        try:
            decrypted = cipher.decrypt(msg['encrypted_content'].encode())
            messages.append({
                'username': msg['username'],
                'content': decrypted.decode(),
                'timestamp': msg['timestamp'],
                'encrypted_content': msg['encrypted_content']  # Exposed for demo
            })
        except:
            messages.append(msg)
    
    return jsonify(messages)

@socketio.on('join_room')
def handle_join_room(data):
    room = data['room']
    username = data['username']
    join_room(room)
    emit('user_joined', {'username': username}, room=room)

@socketio.on('send_message')
def handle_message(data):
    room = data['room']
    username = data['username']
    message = data['message']
    
    # Weak encryption (for demonstration)
    encrypted_content = cipher.encrypt(message.encode()).decode()
    
    message_data = {
        'username': username,
        'encrypted_content': encrypted_content,
        'timestamp': time.time()
    }
    
    # Store message
    if room not in chat_messages:
        chat_messages[room] = []
    chat_messages[room].append(message_data)
    
    # Broadcast to room
    emit('new_message', {
        'username': username,
        'content': message,
        'timestamp': message_data['timestamp']
    }, room=room)

@app.route('/api/debug/messages')  # Vulnerable debug endpoint
def debug_messages():
    return jsonify({
        'all_messages': chat_messages,
        'encryption_key': DEMO_KEY.decode(),
        'active_sessions': user_sessions
    })

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)