import re
from flask import Flask, render_template, request, jsonify, session
from flask_socketio import SocketIO, emit, join_room, leave_room
import jwt, bcrypt, redis, sqlite3, threading, time, hashlib, base64, json
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import numpy as np
from datetime import datetime, timedelta
import os, uuid, requests

app = Flask(__name__)
app.config['SECRET_KEY'] = 'enterprise_whatsapp_2024'
app.config['JWT_SECRET_KEY'] = 'jwt_secret_enterprise_key'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Advanced storage systems
try:
    redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
    redis_available = True
except:
    redis_available = False
    print("Redis not available, using in-memory storage")

# Database initialization
def init_database():
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    # Users table with advanced fields
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            phone TEXT,
            profile_pic TEXT,
            public_key TEXT,
            private_key TEXT,
            mfa_secret TEXT,
            status TEXT DEFAULT 'offline',
            last_seen TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            security_level INTEGER DEFAULT 1,
            failed_login_attempts INTEGER DEFAULT 0,
            account_locked BOOLEAN DEFAULT FALSE,
            session_token TEXT,
            device_fingerprint TEXT
        )
    ''')
    
    # Messages table with encryption metadata
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT NOT NULL,
            sender_id INTEGER NOT NULL,
            content_encrypted TEXT NOT NULL,
            encryption_method TEXT NOT NULL,
            key_id TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            message_type TEXT DEFAULT 'text',
            file_path TEXT,
            delivery_status TEXT DEFAULT 'sent',
            read_status BOOLEAN DEFAULT FALSE,
            edited BOOLEAN DEFAULT FALSE,
            deleted BOOLEAN DEFAULT FALSE,
            forward_count INTEGER DEFAULT 0,
            FOREIGN KEY (sender_id) REFERENCES users (id)
        )
    ''')
    
    # Chat rooms with advanced features
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_rooms (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            room_type TEXT DEFAULT 'private',
            creator_id INTEGER NOT NULL,
            encryption_level INTEGER DEFAULT 1,
            max_members INTEGER DEFAULT 256,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_encrypted BOOLEAN DEFAULT TRUE,
            auto_delete_messages BOOLEAN DEFAULT FALSE,
            message_retention_days INTEGER DEFAULT 30,
            FOREIGN KEY (creator_id) REFERENCES users (id)
        )
    ''')
    
    # Security audit log
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS security_audit (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            action TEXT NOT NULL,
            ip_address TEXT,
            user_agent TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            risk_score INTEGER DEFAULT 0,
            details TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()

init_database()

# Advanced encryption systems
class AdvancedEncryption:
    def __init__(self):
        self.master_key = Fernet.generate_key()
        self.cipher = Fernet(self.master_key)
        self.rsa_keys = {}
        
    def generate_rsa_keypair(self):
        private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        public_key = private_key.public_key()
        
        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        return private_pem.decode(), public_pem.decode()
    
    def hybrid_encrypt(self, message, public_key_pem):
        # Generate symmetric key
        symmetric_key = Fernet.generate_key()
        f = Fernet(symmetric_key)
        
        # Encrypt message with symmetric key
        encrypted_message = f.encrypt(message.encode())
        
        # Encrypt symmetric key with RSA public key
        public_key = serialization.load_pem_public_key(public_key_pem.encode())
        encrypted_key = public_key.encrypt(
            symmetric_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        return {
            'encrypted_message': base64.b64encode(encrypted_message).decode(),
            'encrypted_key': base64.b64encode(encrypted_key).decode()
        }
    
    def hybrid_decrypt(self, encrypted_data, private_key_pem):
        private_key = serialization.load_pem_private_key(private_key_pem.encode(), password=None)
        
        # Decrypt symmetric key
        encrypted_key = base64.b64decode(encrypted_data['encrypted_key'])
        symmetric_key = private_key.decrypt(
            encrypted_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        
        # Decrypt message
        f = Fernet(symmetric_key)
        encrypted_message = base64.b64decode(encrypted_data['encrypted_message'])
        decrypted_message = f.decrypt(encrypted_message)
        
        return decrypted_message.decode()

encryption_system = AdvancedEncryption()

# Advanced security monitoring
class SecurityMonitor:
    def __init__(self):
        self.threat_patterns = {
            'sql_injection': [r"'.*OR.*'", r"UNION.*SELECT", r"DROP.*TABLE"],
            'xss_attack': [r"<script", r"javascript:", r"onload="],
            'brute_force': {'max_attempts': 5, 'time_window': 300},
            'suspicious_ips': set(),
            'rate_limiting': {}
        }
    
    def log_security_event(self, user_id, action, ip_address, user_agent, risk_score=0, details=""):
        conn = sqlite3.connect('enterprise_chat.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO security_audit (user_id, action, ip_address, user_agent, risk_score, details)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, action, ip_address, user_agent, risk_score, details))
        
        conn.commit()
        conn.close()
    
    def detect_threats(self, content, ip_address, user_agent):
        threats = []
        risk_score = 0
        
        # SQL Injection detection
        for pattern in self.threat_patterns['sql_injection']:
            if re.search(pattern, content, re.IGNORECASE):
                threats.append('SQL_INJECTION')
                risk_score += 8
        
        # XSS detection
        for pattern in self.threat_patterns['xss_attack']:
            if re.search(pattern, content, re.IGNORECASE):
                threats.append('XSS_ATTACK')
                risk_score += 6
        
        # Rate limiting check
        current_time = time.time()
        if ip_address in self.threat_patterns['rate_limiting']:
            last_request = self.threat_patterns['rate_limiting'][ip_address]
            if current_time - last_request < 1:  # Less than 1 second
                threats.append('RATE_LIMIT_EXCEEDED')
                risk_score += 4
        
        self.threat_patterns['rate_limiting'][ip_address] = current_time
        
        return threats, risk_score

security_monitor = SecurityMonitor()

# Advanced authentication system
class AdvancedAuth:
    def __init__(self):
        self.session_timeout = 3600  # 1 hour
        self.max_sessions_per_user = 5
    
    def generate_secure_password_hash(self, password):
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password.encode('utf-8'), salt)
        return password_hash.decode('utf-8'), salt.decode('utf-8')
    
    def verify_password(self, password, password_hash):
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    
    def generate_jwt_token(self, user_id, username):
        payload = {
            'user_id': user_id,
            'username': username,
            'exp': datetime.utcnow() + timedelta(hours=1),
            'iat': datetime.utcnow(),
            'session_id': str(uuid.uuid4())
        }
        return jwt.encode(payload, app.config['JWT_SECRET_KEY'], algorithm='HS256')
    
    def verify_jwt_token(self, token):
        try:
            payload = jwt.decode(token, app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    def generate_device_fingerprint(self, user_agent, ip_address):
        fingerprint_data = f"{user_agent}:{ip_address}:{time.time()}"
        return hashlib.sha256(fingerprint_data.encode()).hexdigest()

auth_system = AdvancedAuth()

@app.route('/')
def index():
    return render_template('enterprise_whatsapp.html')

@app.route('/api/advanced_register', methods=['POST'])
def advanced_register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    phone = data.get('phone')
    
    ip_address = request.remote_addr
    user_agent = request.headers.get('User-Agent', '')
    
    # Security validation
    threats, risk_score = security_monitor.detect_threats(
        f"{username}{email}{password}", ip_address, user_agent
    )
    
    if threats:
        security_monitor.log_security_event(
            None, 'REGISTRATION_THREAT_DETECTED', ip_address, user_agent, risk_score, str(threats)
        )
        return jsonify({'error': 'Security threat detected'}), 400
    
    # Password strength validation
    if len(password) < 12:
        return jsonify({'error': 'Password must be at least 12 characters'}), 400
    
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    # Check if user exists
    cursor.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email))
    if cursor.fetchone():
        conn.close()
        return jsonify({'error': 'User already exists'}), 400
    
    # Generate secure credentials
    password_hash, salt = auth_system.generate_secure_password_hash(password)
    private_key, public_key = encryption_system.generate_rsa_keypair()
    device_fingerprint = auth_system.generate_device_fingerprint(user_agent, ip_address)
    
    # Insert user
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, salt, phone, public_key, private_key, device_fingerprint)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (username, email, password_hash, salt, phone, public_key, private_key, device_fingerprint))
    
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    # Generate JWT token
    token = auth_system.generate_jwt_token(user_id, username)
    
    # Log successful registration
    security_monitor.log_security_event(
        user_id, 'USER_REGISTERED', ip_address, user_agent, 0, 'Successful registration'
    )
    
    return jsonify({
        'token': token,
        'user_id': user_id,
        'username': username,
        'public_key': public_key,
        'security_level': 'ENTERPRISE'
    })

@app.route('/api/advanced_login', methods=['POST'])
def advanced_login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    ip_address = request.remote_addr
    user_agent = request.headers.get('User-Agent', '')
    
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    # Get user data
    cursor.execute('''
        SELECT id, username, password_hash, failed_login_attempts, account_locked, private_key, public_key
        FROM users WHERE username = ? OR email = ?
    ''', (username, username))
    
    user_data = cursor.fetchone()
    
    if not user_data:
        security_monitor.log_security_event(
            None, 'LOGIN_FAILED_USER_NOT_FOUND', ip_address, user_agent, 5, f'Username: {username}'
        )
        return jsonify({'error': 'Invalid credentials'}), 401
    
    user_id, db_username, password_hash, failed_attempts, account_locked, private_key, public_key = user_data
    
    # Check if account is locked
    if account_locked:
        security_monitor.log_security_event(
            user_id, 'LOGIN_ATTEMPT_LOCKED_ACCOUNT', ip_address, user_agent, 8, 'Account locked'
        )
        return jsonify({'error': 'Account locked due to security reasons'}), 423
    
    # Verify password
    if not auth_system.verify_password(password, password_hash):
        # Increment failed attempts
        failed_attempts += 1
        lock_account = failed_attempts >= 5
        
        cursor.execute('''
            UPDATE users SET failed_login_attempts = ?, account_locked = ?
            WHERE id = ?
        ''', (failed_attempts, lock_account, user_id))
        conn.commit()
        
        security_monitor.log_security_event(
            user_id, 'LOGIN_FAILED_INVALID_PASSWORD', ip_address, user_agent, 6, 
            f'Failed attempts: {failed_attempts}'
        )
        
        conn.close()
        return jsonify({'error': 'Invalid credentials'}), 401
    
    # Reset failed attempts on successful login
    cursor.execute('''
        UPDATE users SET failed_login_attempts = 0, status = 'online', last_seen = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (user_id,))
    conn.commit()
    conn.close()
    
    # Generate JWT token
    token = auth_system.generate_jwt_token(user_id, db_username)
    
    # Log successful login
    security_monitor.log_security_event(
        user_id, 'LOGIN_SUCCESS', ip_address, user_agent, 0, 'Successful login'
    )
    
    return jsonify({
        'token': token,
        'user_id': user_id,
        'username': db_username,
        'public_key': public_key,
        'private_key': private_key,
        'security_level': 'ENTERPRISE'
    })

@app.route('/api/enterprise_contacts')
def get_enterprise_contacts():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = auth_system.verify_jwt_token(token)
    
    if not payload:
        return jsonify({'error': 'Invalid token'}), 401
    
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, username, email, phone, status, last_seen, public_key, security_level
        FROM users WHERE id != ?
    ''', (payload['user_id'],))
    
    contacts = []
    for row in cursor.fetchall():
        contacts.append({
            'id': row[0],
            'username': row[1],
            'email': row[2],
            'phone': row[3],
            'status': row[4],
            'last_seen': row[5],
            'public_key': row[6],
            'security_level': row[7],
            'profile_pic': f'https://ui-avatars.com/api/?name={row[1]}&background=007bff&color=fff'
        })
    
    conn.close()
    return jsonify(contacts)

@app.route('/api/enterprise_messages/<chat_id>')
def get_enterprise_messages(chat_id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = auth_system.verify_jwt_token(token)
    
    if not payload:
        return jsonify({'error': 'Invalid token'}), 401
    
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    # Get user's private key
    cursor.execute('SELECT private_key FROM users WHERE id = ?', (payload['user_id'],))
    private_key = cursor.fetchone()[0]
    
    # Get messages
    cursor.execute('''
        SELECT m.id, m.content_encrypted, m.encryption_method, m.timestamp, u.username, m.message_type
        FROM messages m
        JOIN users u ON m.sender_id = u.id
        WHERE m.chat_id = ? AND m.deleted = FALSE
        ORDER BY m.timestamp ASC
    ''', (chat_id,))
    
    messages = []
    for row in cursor.fetchall():
        msg_id, encrypted_content, encryption_method, timestamp, sender, msg_type = row
        
        try:
            if encryption_method == 'hybrid':
                encrypted_data = json.loads(encrypted_content)
                decrypted_content = encryption_system.hybrid_decrypt(encrypted_data, private_key)
            else:
                decrypted_content = encrypted_content
            
            messages.append({
                'id': msg_id,
                'sender': sender,
                'content': decrypted_content,
                'timestamp': timestamp,
                'type': msg_type,
                'encryption_method': encryption_method
            })
        except Exception as e:
            messages.append({
                'id': msg_id,
                'sender': 'System',
                'content': '[Encrypted message - decryption failed]',
                'timestamp': timestamp,
                'type': 'system',
                'encryption_method': encryption_method
            })
    
    conn.close()
    return jsonify(messages)

@socketio.on('enterprise_join_chat')
def handle_enterprise_join_chat(data):
    token = data.get('token')
    chat_id = data.get('chat_id')
    
    payload = auth_system.verify_jwt_token(token)
    if not payload:
        emit('error', {'message': 'Invalid token'})
        return
    
    join_room(chat_id)
    emit('user_joined', {
        'username': payload['username'],
        'security_level': 'ENTERPRISE'
    }, room=chat_id)

@socketio.on('send_enterprise_message')
def handle_enterprise_message(data):
    token = data.get('token')
    chat_id = data.get('chat_id')
    content = data.get('content')
    recipient_public_key = data.get('recipient_public_key')
    
    payload = auth_system.verify_jwt_token(token)
    if not payload:
        emit('error', {'message': 'Invalid token'})
        return
    
    # Security threat detection
    ip_address = request.environ.get('REMOTE_ADDR', 'unknown')
    user_agent = request.environ.get('HTTP_USER_AGENT', 'unknown')
    
    threats, risk_score = security_monitor.detect_threats(content, ip_address, user_agent)
    
    if threats:
        security_monitor.log_security_event(
            payload['user_id'], 'MESSAGE_THREAT_DETECTED', ip_address, user_agent, 
            risk_score, str(threats)
        )
        emit('error', {'message': 'Security threat detected in message'})
        return
    
    # Encrypt message using hybrid encryption
    encrypted_data = encryption_system.hybrid_encrypt(content, recipient_public_key)
    
    # Store in database
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO messages (chat_id, sender_id, content_encrypted, encryption_method)
        VALUES (?, ?, ?, ?)
    ''', (chat_id, payload['user_id'], json.dumps(encrypted_data), 'hybrid'))
    
    message_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    # Broadcast message
    emit('new_enterprise_message', {
        'id': message_id,
        'sender': payload['username'],
        'content': content,
        'timestamp': datetime.now().isoformat(),
        'encryption_method': 'hybrid',
        'security_level': 'ENTERPRISE'
    }, room=chat_id)

@app.route('/api/security_dashboard')
def security_dashboard():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = auth_system.verify_jwt_token(token)
    
    if not payload:
        return jsonify({'error': 'Invalid token'}), 401
    
    conn = sqlite3.connect('enterprise_chat.db')
    cursor = conn.cursor()
    
    # Get security events for the user
    cursor.execute('''
        SELECT action, ip_address, timestamp, risk_score, details
        FROM security_audit
        WHERE user_id = ?
        ORDER BY timestamp DESC
        LIMIT 50
    ''', (payload['user_id'],))
    
    security_events = []
    for row in cursor.fetchall():
        security_events.append({
            'action': row[0],
            'ip_address': row[1],
            'timestamp': row[2],
            'risk_score': row[3],
            'details': row[4]
        })
    
    # Get system-wide threat statistics
    cursor.execute('''
        SELECT COUNT(*) as total_events,
               AVG(risk_score) as avg_risk_score,
               MAX(risk_score) as max_risk_score
        FROM security_audit
        WHERE timestamp > datetime('now', '-24 hours')
    ''')
    
    stats = cursor.fetchone()
    
    conn.close()
    
    return jsonify({
        'user_events': security_events,
        'system_stats': {
            'total_events_24h': stats[0],
            'average_risk_score': stats[1] or 0,
            'max_risk_score': stats[2] or 0
        },
        'security_level': 'ENTERPRISE',
        'threat_detection': 'ACTIVE'
    })

# Advanced file upload with security scanning
@app.route('/api/upload_secure_file', methods=['POST'])
def upload_secure_file():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = auth_system.verify_jwt_token(token)
    
    if not payload:
        return jsonify({'error': 'Invalid token'}), 401
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    # Security validation
    allowed_extensions = {'.txt', '.pdf', '.doc', '.docx', '.jpg', '.png', '.gif'}
    file_ext = os.path.splitext(file.filename)[1].lower()
    
    if file_ext not in allowed_extensions:
        return jsonify({'error': 'File type not allowed'}), 400
    
    # Virus scanning simulation
    file_content = file.read()
    file.seek(0)
    
    # Simple malware signature detection
    malware_signatures = [b'EICAR', b'X5O!P%@AP[4\\PZX54(P^)7CC)7}']
    for signature in malware_signatures:
        if signature in file_content:
            security_monitor.log_security_event(
                payload['user_id'], 'MALWARE_DETECTED', request.remote_addr, 
                request.headers.get('User-Agent', ''), 10, f'File: {file.filename}'
            )
            return jsonify({'error': 'Malware detected in file'}), 400
    
    # Save file securely
    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join('secure_uploads', filename)
    
    os.makedirs('secure_uploads', exist_ok=True)
    file.save(file_path)
    
    return jsonify({
        'file_id': filename,
        'original_name': file.filename,
        'size': len(file_content),
        'security_scanned': True
    })

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=4000, debug=True)