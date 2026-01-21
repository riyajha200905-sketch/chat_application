from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room, leave_room
import logging

# Initialize Flask App
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

# Store connected users: {session_id: username}
users = {}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print(f"Client connected: {request.sid}")

@socketio.on('disconnect')
def handle_disconnect():
    username = users.get(request.sid)
    if username:
        del users[request.sid]
        print(f"User disconnected: {username}")
        # Build system message
        msg = {
            'username': 'System',
            'message': f'{username} has left the chat.',
            'timestamp': 'Now' 
        }
        emit('message', msg, broadcast=True)

@socketio.on('join')
def handle_join(data):
    username = data.get('username')
    users[request.sid] = username
    print(f"User joined: {username}")
    
    msg = {
        'username': 'System',
        'message': f'{username} has joined the chat.',
        'timestamp': 'Now'
    }
    emit('message', msg, broadcast=True)

@socketio.on('send_message')
def handle_message(data):
    username = users.get(request.sid, "Anonymous")
    message_text = data.get('message')
    
    if message_text:
        msg = {
            'username': username,
            'message': message_text,
            'timestamp': 'Now' # You could use datetime here
        }
        emit('message', msg, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5001, debug=True)
