# app/network.py
import socket, threading, json
from typing import Callable
from app.utlis import log

def encode(obj: dict) -> bytes:
    """Encode dict to JSON with newline separator"""
    return (json.dumps(obj) + "\n").encode("utf-8")

def decode(line: bytes) -> dict:
    """Decode JSON from bytes"""
    return json.loads(line.decode("utf-8"))

class ChatServer:
    """TCP chat server with broadcast functionality"""
    
    def __init__(self, host="0.0.0.0", port=5000):
        self.host, self.port = host, port
        self.clients = []
        self.lock = threading.Lock()

    def start(self, on_receive: Callable[[dict], None] = None):
        """Start server and listen for clients"""
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((self.host, self.port))
        srv.listen(5)
        log(f"Server listening on {self.host}:{self.port}")

        def accept_loop():
            while True:
                try:
                    cs, addr = srv.accept()
                    with self.lock:
                        self.clients.append((cs, addr))
                    log(f"Client connected: {addr}")
                    threading.Thread(target=handle_client, args=(cs, addr), daemon=True).start()
                except Exception as e:
                    log(f"Accept error: {e}")

        def handle_client(cs, addr):
            """Handle individual client connection"""
            buf = b""
            try:
                while True:
                    data = cs.recv(4096)
                    if not data:
                        break
                    buf += data
                    while b"\n" in buf:
                        line, buf = buf.split(b"\n", 1)
                        try:
                            env = decode(line)  # {'sender','message','signature'}
                            log(f"Server received from {env.get('sender')}: {env.get('message')[:50]}")
                            if on_receive:
                                on_receive(env)
                            self.broadcast(encode(env), exclude=cs)
                        except Exception as e:
                            log(f"Error processing message: {e}")
            except Exception as e:
                log(f"Client error {addr}: {e}")
            finally:
                cs.close()
                with self.lock:
                    self.clients = [c for c in self.clients if c[0] is not cs]
                log(f"Client disconnected: {addr}")

        threading.Thread(target=accept_loop, daemon=True).start()

    def broadcast(self, data: bytes, exclude=None):
        """Broadcast message to all connected clients except sender"""
        with self.lock:
            for sock, _ in list(self.clients):
                if sock is exclude:
                    continue
                try:
                    sock.sendall(data)
                except Exception as e:
                    log(f"Broadcast error: {e}")

class ChatClient:
    """TCP chat client with receive loop"""
    
    def __init__(self, host="127.0.0.1", port=5000):
        self.host, self.port = host, port
        self.sock = None

    def connect(self, on_receive: Callable[[dict], None]):
        """Connect to server and start receive loop"""
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.host, self.port))
            log(f"Client connected to {self.host}:{self.port}")

            def recv_loop():
                buf = b""
                try:
                    while True:
                        data = self.sock.recv(4096)
                        if not data:
                            break
                        buf += data
                        while b"\n" in buf:
                            line, buf = buf.split(b"\n", 1)
                            try:
                                env = decode(line)
                                on_receive(env)
                            except Exception as e:
                                log(f"Error processing received message: {e}")
                except Exception as e:
                    log(f"Receive error: {e}")
            
            threading.Thread(target=recv_loop, daemon=True).start()
        except Exception as e:
            log(f"Connection error: {e}")
            raise

    def send(self, envelope: dict):
        """Send message envelope to server"""
        try:
            self.sock.sendall(encode(envelope))
        except Exception as e:
            log(f"Send error: {e}")
            raise