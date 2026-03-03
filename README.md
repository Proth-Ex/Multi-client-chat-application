# Multi-Client Chat Room (Console-Based)

## Overview

This is a console-based multi-client chat room application built using Python and socket programming.
The application allows multiple clients to connect to a central server and exchange messages in real time.

The project demonstrates networking fundamentals, concurrent client handling, and basic server-client architecture.

---

## Features

* Multiple clients can connect simultaneously
* Real-time message broadcasting
* Server handles concurrent connections
* Simple console-based interface
* Lightweight and easy to run

---

## Tech Stack

* Python
* Socket Programming
* Threading (for handling multiple clients)

---

## Project Structure

```
chat-room/
│
├── server.py      # Handles client connections and message broadcasting
├── client.py      # Connects to server and sends/receives messages
└── README.md
```

---

## How It Works

1. The server listens for incoming client connections.
2. When a client connects, a new thread is created to handle communication.
3. Messages sent by one client are broadcast to all connected clients.
4. The server maintains a list of active client connections.

---

## Installation & Setup

### 1. Clone the Repository

```
git clone <your-repo-url>
cd chat-room
```

### 2. Run the Server

```
python server.py
```

### 3. Run Clients (in separate terminals)

```
python client.py
```

---

## Learning Outcomes

* Understanding TCP socket communication
* Managing multiple client connections using threading
* Designing basic client-server architecture
* Handling concurrent communication

---

## Future Improvements

* GUI-based client
* Private messaging feature
* Authentication system
* Message encryption

---

## Author

Pratik Murkar
