# Simple Chat Application (Client-Server)

A multi-client real-time chat application built with Python using raw socket programming and multithreading. No external libraries needed.

## Features
- Multiple clients can connect to a single server simultaneously
- Each client gets its own thread — the server never blocks waiting for one user
- Broadcast messages to all connected clients
- Join/leave notifications
- `/quit` command to disconnect gracefully
- Handles abrupt disconnections without crashing the server

## Tech Stack
Python · Sockets · Multithreading · TCP/IP

## How to Run

### 1. Start the server (in one terminal)
```bash
python server.py
```

### 2. Connect clients (in separate terminals)
```bash
python client.py
```
Open as many client terminals as you want — each one is a separate user.

### 3. Chat
Type messages and press Enter. Type `/quit` to leave.

## Architecture
```
Server (server.py)
  └── Listens on 127.0.0.1:5555
  └── For each client: spawns a new thread (handle_client)
  └── Broadcasts messages to all other connected clients

Client (client.py)
  └── Main thread  → reads keyboard input, sends to server
  └── recv_thread  → listens for incoming messages from server
```
