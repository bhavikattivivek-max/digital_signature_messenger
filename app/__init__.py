"""
Digital Signature Messenger application package.

Demonstrates RSA digital signatures for message authentication in a chat system.
Every message is cryptographically signed by the sender and verified by receivers.

Main Components:
- crypto.py: RSA key management and signature operations
- network.py: TCP server/client with broadcast functionality
- gui.py: Tkinter GUI for visual chat experience
- utlis.py: Logging, security scoring, and utilities
"""

from app.crypto import RSAService
from app.network import ChatServer, ChatClient
from app.utlis import log, init_log, SecurityScorer

__all__ = [
    "RSAService",
    "ChatServer", 
    "ChatClient",
    "log",
    "init_log",
    "SecurityScorer"
]

__version__ = "1.0.0"
__author__ = "Cryptography Learning Project"
