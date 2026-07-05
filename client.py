import socket
import threading
import sys

HOST = "127.0.0.1"
PORT = 5555

def receive_messages(sock):
    """Continuously listen for messages from the server."""
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("\n[Disconnected from server]")
                break
            print(data.decode(), end="", flush=True)
        except (ConnectionResetError, OSError):
            print("\n[Connection lost]")
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
    except ConnectionRefusedError:
        print(f"Could not connect to {HOST}:{PORT}. Is the server running?")
        sys.exit(1)

    print(f"Connected to chat server at {HOST}:{PORT}")

    # Start a background thread to receive messages
    recv_thread = threading.Thread(target=receive_messages, args=(client,), daemon=True)
    recv_thread.start()

    # Main thread handles sending
    try:
        while True:
            msg = input()
            if not msg:
                continue
            client.sendall(msg.encode())
            if msg.lower() == "/quit":
                break
    except (KeyboardInterrupt, EOFError):
        client.sendall("/quit".encode())
    finally:
        client.close()
        print("Disconnected.")

if __name__ == "__main__":
    start_client()
