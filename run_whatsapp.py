#!/usr/bin/env python3
"""
WhatsApp Demo - Working Version (No Unicode Issues)
"""

from flask import Flask, render_template_string, request, jsonify
import json, time, hashlib
from cryptography.fernet import Fernet

app = Flask(__name__)
app.config['SECRET_KEY'] = 'whatsapp_demo_key'

# Storage
users = {}
messages = {}
user_sessions = {}

# Weak encryption for demo
ENCRYPTION_KEY = Fernet.generate_key()
cipher = Fernet(ENCRYPTION_KEY)

# HTML template embedded
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>WhatsApp Demo - Vulnerable Version</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #e5ddd5; }
        .container { max-width: 800px; margin: 0 auto; background: white; border-radius: 10px; padding: 20px; }
        .header { text-align: center; color: #25d366; margin-bottom: 20px; }
        .warning { background: #fff3cd; border: 1px solid #ffeaa7; padding: 10px; border-radius: 5px; margin-bottom: 20px; }
        .login-form { margin-bottom: 20px; }
        .chat-area { display: none; }
        .messages { height: 300px; overflow-y: auto; border: 1px solid #ddd; padding: 10px; margin-bottom: 10px; background: #f9f9f9; }
        .message { margin-bottom: 10px; padding: 8px; background: white; border-radius: 5px; }
        .message-input { width: 70%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; }
        .send-btn { width: 25%; padding: 10px; background: #25d366; color: white; border: none; border-radius: 5px; cursor: pointer; }
        .debug-info { background: #ffebee; padding: 10px; margin-top: 20px; border-radius: 5px; font-family: monospace; font-size: 12px; }
        input, button { padding: 8px; margin: 5px; border: 1px solid #ddd; border-radius: 3px; }
        .contacts { background: #f0f0f0; padding: 10px; margin: 10px 0; border-radius: 5px; }
        .contact-item { cursor: pointer; padding: 5px; border: 1px solid #ddd; margin: 5px 0; border-radius: 3px; background: white; }
        .contact-item:hover { background: #e8f5e8; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>WhatsApp Demo - Vulnerable Version</h1>
            <p>Traditional Encryption (Easily Hackable)</p>
        </div>
        
        <div class="warning">
            <strong>Security Warning:</strong> This app has intentional vulnerabilities for demonstration purposes.
        </div>
        
        <div class="login-form" id="loginForm">
            <h3>Login / Register</h3>
            <input type="text" id="username" placeholder="Username" required>
            <input type="password" id="password" placeholder="Password" required>
            <input type="text" id="phone" placeholder="Phone Number">
            <button onclick="login()">Login</button>
            <button onclick="register()">Register</button>
        </div>
        
        <div class="chat-area" id="chatArea">
            <h3>Welcome, <span id="currentUser"></span>!</h3>
            
            <div class="contacts" id="contacts">
                <h4>Contacts:</h4>
                <div id="contactsList"></div>
                <button onclick="loadContacts()">Refresh Contacts</button>
            </div>
            
            <div>
                <h4>Chat with: <span id="chatWith">Select a contact</span></h4>
                <div class="messages" id="messages"></div>
                <div>
                    <input type="text" id="messageInput" class="message-input" placeholder="Type your message..." onkeypress="handleKeyPress(event)">
                    <button class="send-btn" onclick="sendMessage()">Send</button>
                </div>
            </div>
            
            <div class="debug-info">
                <strong>Debug Info (Exposed for Demo):</strong><br>
                Session ID: <span id="sessionId">Not logged in</span><br>
                Encryption Key: <span id="encryptionKey">Not available</span><br>
                <button onclick="showDebugData()">Show All Data (Vulnerable Endpoint)</button>
            </div>
        </div>
    </div>

    <script>
        let currentUser = '';
        let currentChat = '';
        let sessionId = '';

        function register() {
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            const phone = document.getElementById('phone').value || '123-456-7890';
            
            if (!username || !password) {
                alert('Please enter username and password');
                return;
            }

            fetch('/api/register', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({username: username, password: password, phone: phone})
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    alert(data.error);
                    return;
                }
                handleLoginSuccess(data);
            })
            .catch(error => {
                alert('Registration failed: ' + error);
            });
        }

        function login() {
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            
            if (!username || !password) {
                alert('Please enter username and password');
                return;
            }

            fetch('/api/login', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({username: username, password: password})
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    alert(data.error);
                    return;
                }
                handleLoginSuccess(data);
            })
            .catch(error => {
                alert('Login failed: ' + error);
            });
        }

        function handleLoginSuccess(data) {
            currentUser = data.user ? data.user.username || document.getElementById('username').value : document.getElementById('username').value;
            sessionId = data.session_id;
            
            document.getElementById('sessionId').textContent = sessionId;
            document.getElementById('encryptionKey').textContent = data.encryption_key ? data.encryption_key.substring(0, 20) + '...' : 'Available';
            document.getElementById('currentUser').textContent = currentUser;
            
            document.getElementById('loginForm').style.display = 'none';
            document.getElementById('chatArea').style.display = 'block';
            
            loadContacts();
        }

        function loadContacts() {
            fetch(`/api/contacts?user=${currentUser}`)
            .then(response => response.json())
            .then(contacts => {
                const contactsList = document.getElementById('contactsList');
                contactsList.innerHTML = '';
                
                if (contacts.length === 0) {
                    contactsList.innerHTML = '<p>No other users online. Register another user in a new tab!</p>';
                } else {
                    contacts.forEach(contact => {
                        const contactDiv = document.createElement('div');
                        contactDiv.className = 'contact-item';
                        contactDiv.onclick = () => openChat(contact.username);
                        contactDiv.innerHTML = `<strong>${contact.username}</strong><br><small>${contact.phone}</small>`;
                        contactsList.appendChild(contactDiv);
                    });
                }
            })
            .catch(error => {
                console.error('Failed to load contacts:', error);
            });
        }

        function openChat(contactName) {
            currentChat = `${currentUser}_${contactName}`;
            document.getElementById('chatWith').textContent = contactName;
            
            // Highlight selected contact
            document.querySelectorAll('.contact-item').forEach(item => {
                item.style.backgroundColor = item.textContent.includes(contactName) ? '#dcf8c6' : 'white';
            });
            
            loadMessages();
        }

        function loadMessages() {
            if (!currentChat) return;
            
            fetch(`/api/messages/${currentChat}?user=${currentUser}`)
            .then(response => response.json())
            .then(messages => {
                const messagesDiv = document.getElementById('messages');
                messagesDiv.innerHTML = '';
                
                messages.forEach(msg => {
                    addMessage(msg.sender, msg.content, msg.timestamp);
                });
            })
            .catch(error => {
                console.error('Failed to load messages:', error);
            });
        }

        function sendMessage() {
            const messageInput = document.getElementById('messageInput');
            const content = messageInput.value.trim();
            
            if (!content || !currentChat) {
                alert('Please select a contact and enter a message');
                return;
            }
            
            fetch('/api/send_message', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    chat_id: currentChat,
                    sender: currentUser,
                    content: content
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    addMessage(currentUser, content, Date.now() / 1000);
                    messageInput.value = '';
                } else {
                    alert('Failed to send message');
                }
            })
            .catch(error => {
                console.error('Failed to send message:', error);
            });
        }

        function addMessage(sender, content, timestamp) {
            const messagesDiv = document.getElementById('messages');
            const messageDiv = document.createElement('div');
            messageDiv.className = 'message';
            
            const time = new Date(timestamp * 1000).toLocaleTimeString();
            const isCurrentUser = sender === currentUser;
            
            messageDiv.style.backgroundColor = isCurrentUser ? '#dcf8c6' : 'white';
            messageDiv.style.marginLeft = isCurrentUser ? '20%' : '0';
            messageDiv.style.marginRight = isCurrentUser ? '0' : '20%';
            
            messageDiv.innerHTML = `<strong>${sender}</strong> <small>(${time})</small><br>${content}`;
            
            messagesDiv.appendChild(messageDiv);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }

        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }

        function showDebugData() {
            fetch('/api/debug/all_data')
            .then(response => response.json())
            .then(data => {
                const debugWindow = window.open('', '_blank', 'width=800,height=600');
                debugWindow.document.write(`
                    <html>
                    <head><title>SECURITY BREACH - All Data Exposed</title></head>
                    <body style="font-family: monospace; padding: 20px; background: #ffebee;">
                        <h1 style="color: red;">SECURITY BREACH DETECTED!</h1>
                        <p><strong>All sensitive data has been exposed through the debug endpoint:</strong></p>
                        <pre style="background: white; padding: 15px; border: 1px solid red; overflow: auto;">
${JSON.stringify(data, null, 2)}
                        </pre>
                        <p style="color: red;"><strong>This demonstrates why traditional encryption is vulnerable!</strong></p>
                    </body>
                    </html>
                `);
            })
            .catch(error => {
                alert('Debug endpoint failed: ' + error);
            });
        }

        // Auto-refresh contacts every 10 seconds
        setInterval(() => {
            if (currentUser) {
                loadContacts();
            }
        }, 10000);
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    phone = data.get('phone', '123-456-7890')
    
    if username in users:
        return jsonify({'error': 'User already exists'}), 400
    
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
        return jsonify([])
    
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
            decrypted_messages.append({
                'id': msg.get('id', 'unknown'),
                'sender': msg.get('sender', 'unknown'),
                'content': '[Decryption failed]',
                'timestamp': msg.get('timestamp', time.time()),
                'status': 'error'
            })
    
    return jsonify(decrypted_messages)

@app.route('/api/send_message', methods=['POST'])
def send_message():
    data = request.json
    chat_id = data.get('chat_id')
    sender = data.get('sender')
    content = data.get('content')
    
    if not all([chat_id, sender, content]):
        return jsonify({'error': 'Missing required fields'}), 400
    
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
    
    return jsonify({'success': True, 'message_id': message['id']})

@app.route('/api/debug/all_data')  # Vulnerable endpoint
def debug_all_data():
    return jsonify({
        'SECURITY_BREACH': 'ALL DATA EXPOSED!',
        'users': users,
        'messages': messages,
        'sessions': user_sessions,
        'encryption_key': ENCRYPTION_KEY.decode(),
        'vulnerability_info': {
            'type': 'Debug endpoint exposure',
            'severity': 'CRITICAL',
            'description': 'This endpoint exposes all sensitive application data',
            'impact': 'Complete system compromise'
        }
    })

if __name__ == '__main__':
    print("=" * 60)
    print("VULNERABLE WHATSAPP DEMO STARTING")
    print("=" * 60)
    print("URL: http://localhost:3000")
    print("")
    print("SECURITY WARNINGS:")
    print("- This app has intentional vulnerabilities")
    print("- Weak MD5 password hashing")
    print("- Exposed debug endpoints")
    print("- Encryption keys transmitted in plaintext")
    print("- No input validation")
    print("")
    print("DEMO INSTRUCTIONS:")
    print("1. Open http://localhost:3000 in your browser")
    print("2. Register 2+ users (use different browser tabs)")
    print("3. Send messages between users")
    print("4. Click 'Show All Data' to see security breach")
    print("5. Use penetration tools to exploit vulnerabilities")
    print("")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(host='127.0.0.1', port=3000, debug=False)