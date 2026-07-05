import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

clients = {}   # socket -> username
lock    = threading.Lock()

def broadcast(message, sender_sock=None):
    """Send a message to all connected clients except the sender."""
    with lock:
        for sock in list(clients):
            if sock != sender_sock:
                try:
                    sock.sendall(message.encode())
                except Exception:
                    remove_client(sock)

def remove_client(sock):
    with lock:
        username = clients.pop(sock, "Unknown")
    sock.close()
    print(f"[DISCONNECTED] {username}")
    broadcast(f"[Server] {username} has left the chat.\n")

def handle_client(sock, addr):
    try:
        sock.sendall("Enter your username: ".encode())
        username = sock.recv(1024).decode().strip()
        with lock:
            clients[sock] = username
        print(f"[CONNECTED] {username} from {addr}")
        broadcast(f"[Server] {username} joined the chat!\n", sender_sock=sock)
        sock.sendall(f"Welcome {username}! Type /quit to exit.\n".encode())

        while True:
            data = sock.recv(1024)
            if not data:
                break
            message = data.decode().strip()
            if message.lower() == "/quit":
                break
            print(f"[{username}] {message}")
            broadcast(f"[{username}]: {message}\n", sender_sock=sock)
    except (ConnectionResetError, OSError):
        pass
    finally:
        remove_client(sock)

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(10)
    print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")
    print("Waiting for clients...\n")

    try:
        while True:
            sock, addr = server.accept()
            t = threading.Thread(target=handle_client, args=(sock, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        print("\n[SERVER] Shutting down.")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()
