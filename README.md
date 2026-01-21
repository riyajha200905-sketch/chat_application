# Chat Application

A real-time chat application featuring a premium UI, available as both a Streamlit web app and a Flask-SocketIO application.

## Features

*   **Real-time Messaging**: Instant communication.
*   **Premium UI**: Glassmorphism design with smooth animations and gradients.
*   **System Messages**: Alerts when users join or leave the chat.
*   **Persistence**: Message history is saved using SQLite (`chat.db`).

## 🚀 Quick Start (Streamlit)

This is the recommended way to run the application for a simple, interactive web interface.

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the App**:
    ```bash
    streamlit run streamlit_app.py
    ```

## 🌐 Quick Start (Flask)

If you prefer the original Flask implementation with WebSockets:

1.  **Run the Server**:
    ```bash
    python app.py
    ```
2.  Open your browser to `http://localhost:5001`.

## ☁️ Deployment

### Streamlit Community Cloud
1.  Push this repository to GitHub.
2.  Go to [share.streamlit.io](https://share.streamlit.io/).
3.  Deploy a new app using your repository.
4.  Set the main file path to `streamlit_app.py`.
