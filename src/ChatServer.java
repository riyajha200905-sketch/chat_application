import java.io.*;
import java.net.*;
import java.util.*;

public class ChatServer {
    private int port;
    private Set<ClientHandler> clientHandlers = new HashSet<>();

    public ChatServer(int port) {
        this.port = port;
    }

    public void start() {
        try (ServerSocket serverSocket = new ServerSocket(port)) {
            System.out.println("Chat Server is listening on port " + port);

            while (true) {
                Socket socket = serverSocket.accept();
                System.out.println("New client connected: " + socket.getInetAddress());

                ClientHandler clientHandler = new ClientHandler(socket, this);
                clientHandlers.add(clientHandler);
                new Thread(clientHandler).start();
            }
        } catch (IOException ex) {
            System.out.println("Error in the server: " + ex.getMessage());
            ex.printStackTrace();
        }
    }

    void broadcast(String message, ClientHandler excludeClient) {
        for (ClientHandler client : clientHandlers) {
            if (client != excludeClient) {
                client.sendMessage(message);
            }
        }
    }

    void removeClient(ClientHandler client) {
        clientHandlers.remove(client);
        System.out.println("A client has disconnected.");
    }

    public static void main(String[] args) {
        int port = 12345;
        ChatServer server = new ChatServer(port);
        server.start();
    }

    // ClientHandler Inner Class
    class ClientHandler implements Runnable {
        private Socket socket;
        private ChatServer server;
        private PrintWriter writer;

        public ClientHandler(Socket socket, ChatServer server) {
            this.socket = socket;
            this.server = server;
        }

        @Override
        public void run() {
            try {
                InputStream input = socket.getInputStream();
                BufferedReader reader = new BufferedReader(new InputStreamReader(input));

                OutputStream output = socket.getOutputStream();
                writer = new PrintWriter(output, true);

                printUsers();

                String clientMessage;
                while ((clientMessage = reader.readLine()) != null) {
                    System.out.println("Received: " + clientMessage);
                    server.broadcast(clientMessage, this);
                }

            } catch (IOException ex) {
                System.out.println("Error in ClientHandler: " + ex.getMessage());
            } finally {
                server.removeClient(this);
                try {
                    socket.close();
                } catch (IOException ex) {
                    ex.printStackTrace();
                }
            }
        }

        void sendMessage(String message) {
            writer.println(message);
        }
        
        void printUsers() {
            if (server.clientHandlers.isEmpty()) return;
            writer.println("Connected users: " + server.clientHandlers.size());
        }
    }
}
