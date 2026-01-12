from flask import Flask, render_template, request, jsonify
from flask_bcrypt import Bcrypt
import os
import jwt
import datetime
from functools import wraps
import sqlite3
from contextlib import contextmanager

import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-this-in-production')
app.config['DATABASE'] = os.environ.get('DATABASE', 'task_manager.db')
bcrypt = Bcrypt(app)

# Database connection context manager
@contextmanager
def get_db():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

# Initialize database
def init_db():
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_email TEXT NOT NULL,
                title TEXT NOT NULL,
                completed BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_email) REFERENCES users (email)
            )
        ''')
        conn.commit()

# Initialize database when app starts
with app.app_context():
    init_db()

# Token required decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            token = token.split(' ')[1]
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            current_user = data['email']
        except:
            return jsonify({'message': 'Token is invalid'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

# Routes
@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/signup')
def signup_page():
    return render_template('signup.html')

@app.route('/tasks')
def tasks_page():
    return render_template('tasks.html')

# API Routes
@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    
    with get_db() as conn:
        user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        if user:
            return jsonify({'message': 'User already exists'}), 400
        
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        conn.execute('INSERT INTO users (name, email, password) VALUES (?, ?, ?)',
                    (name, email, hashed_password))
        conn.commit()
    
    return jsonify({'message': 'User created successfully'}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    with get_db() as conn:
        user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        
        if not user or not bcrypt.check_password_hash(user['password'], password):
            return jsonify({'message': 'Invalid credentials'}), 401
    
    token = jwt.encode({
        'email': email,
        'exp': datetime.datetime.now(datetime.UTC) + datetime.timedelta(hours=24)
    }, app.config['SECRET_KEY'], algorithm='HS256')
    
    return jsonify({'token': token, 'message': 'Login successful'}), 200

@app.route('/api/tasks', methods=['GET'])
@token_required
def get_tasks(current_user):
    with get_db() as conn:
        tasks = conn.execute(
            'SELECT * FROM tasks WHERE user_email = ? ORDER BY created_at DESC',
            (current_user,)
        ).fetchall()
        
        task_list = [{
            'id': task['id'],
            'title': task['title'],
            'completed': bool(task['completed'])
        } for task in tasks]
    
    return jsonify({'tasks': task_list}), 200

@app.route('/api/tasks', methods=['POST'])
@token_required
def create_task(current_user):
    data = request.get_json()
    title = data.get('title')
    
    with get_db() as conn:
        cursor = conn.execute(
            'INSERT INTO tasks (user_email, title) VALUES (?, ?)',
            (current_user, title)
        )
        conn.commit()
        task_id = cursor.lastrowid
    
    new_task = {'id': task_id, 'title': title, 'completed': False}
    return jsonify({'message': 'Task created', 'task': new_task}), 201

@app.route('/api/tasks/<int:task_id>/complete', methods=['PUT'])
@token_required
def complete_task(current_user, task_id):
    with get_db() as conn:
        task = conn.execute(
            'SELECT * FROM tasks WHERE id = ? AND user_email = ?',
            (task_id, current_user)
        ).fetchone()
        
        if not task:
            return jsonify({'message': 'Task not found'}), 404
        
        conn.execute('UPDATE tasks SET completed = 1 WHERE id = ?', (task_id,))
        conn.commit()
    
    return jsonify({'message': 'Task completed'}), 200

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
@token_required
def delete_task(current_user, task_id):
    with get_db() as conn:
        task = conn.execute(
            'SELECT * FROM tasks WHERE id = ? AND user_email = ?',
            (task_id, current_user)
        ).fetchone()
        
        if not task:
            return jsonify({'message': 'Task not found'}), 404
        
        conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
    
    return jsonify({'message': 'Task deleted'}), 200

if __name__ == '__main__':
    print("Starting Flask application...")
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))