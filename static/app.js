const socket = io();

// DOM Elements
const loginModal = document.getElementById('login-modal');
const usernameInput = document.getElementById('username-input');
const joinBtn = document.getElementById('join-btn');
const chatContainer = document.querySelector('.chat-container');
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const chatMessages = document.getElementById('chat-messages');
const currentUserDisplay = document.getElementById('current-user-display');

let myUsername = '';

// Join Chat
joinBtn.addEventListener('click', joinChat);
usernameInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') joinChat();
});

function joinChat() {
    const username = usernameInput.value.trim();
    if (username) {
        myUsername = username;
        // Hide modal
        loginModal.classList.add('hidden');
        // Show chat
        chatContainer.classList.remove('hidden'); // It was opacity:0 handled by CSS
        chatContainer.classList.add('visible');

        currentUserDisplay.textContent = `Logged in as: ${myUsername}`;

        // Emit join event
        socket.emit('join', { username: myUsername });

        // Focus input
        messageInput.focus();
    }
}

// Send Message
sendBtn.addEventListener('click', sendMessage);
messageInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});

function sendMessage() {
    const message = messageInput.value.trim();
    if (message) {
        socket.emit('send_message', { message: message });
        messageInput.value = '';
    }
}

// Receive Message
socket.on('message', (data) => {
    appendMessage(data);
});

function appendMessage(data) {
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message');

    if (data.username === 'System') {
        messageDiv.classList.add('system');
        messageDiv.innerHTML = `<p>${data.message}</p>`;
    } else {
        const isMe = data.username === myUsername;
        messageDiv.classList.add(isMe ? 'me' : 'other');

        const userHtml = isMe ? '' : `<span class="username">${data.username}</span>`;
        messageDiv.innerHTML = `${userHtml}<p>${data.message}</p>`;
    }

    chatMessages.appendChild(messageDiv);
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}
