# 🔐 Digitally Signed Chat Application

A secure messaging application that demonstrates **RSA digital signatures** for message authentication and non-repudiation. Every message is cryptographically signed by the sender and verified by receivers to guarantee authenticity.

## 📋 Features

### Core Security Features
- **RSA 2048-bit Digital Signatures**: Every outgoing message is signed with the sender's private key
- **Message Verification**: Receivers verify signatures using the sender's public key
- **Tamper Detection**: Alerts if a message has been modified or signature is invalid
- **Non-repudiation**: Sender cannot deny having sent a message (signature proves authenticity)

### Tracking & Scoring
- **Security Scoring System**: Tracks signature mismatches per user
- **Score Calculation**: Percentage of valid messages (0-100%, higher is better)
- **Mismatch Tracking**: Records and displays frequency of failed verifications per user
- **Persistent Storage**: Scores saved to JSON for session-to-session tracking

### Communication
- **Broadcast Architecture**: Server broadcasts signed messages to all connected clients
- **Real-time Verification**: Messages verified on receipt with immediate visual feedback
- **Dual Interfaces**: 
  - **GUI Client** (`app/gui.py`): Full-featured Tkinter interface with styled message display
  - **CLI Client** (`run_client.py`): Terminal-based client with inline commands

## 🏗️ Architecture

### Module Structure
```
app/
├── crypto.py      # RSA key management and signing/verification
├── network.py     # TCP server/client with message broadcasting
├── gui.py         # Tkinter GUI for visual chat
├── utlis.py       # Utilities, logging, security scoring
└── __init__.py    # Package initialization
```

### Data Flow
1. **Sending**: User types message → Sign with private key → Send to server
2. **Broadcasting**: Server receives signed message → Broadcasts to all clients
3. **Receiving**: Client receives message → Verify signature → Display with status
4. **Scoring**: Invalid signatures recorded → Score updated → Displayed in GUI

## 🚀 Quick Start

### Prerequisites
```bash
pip install pycryptodome
```

### Start Server
```bash
python run_server.py
```
Server listens on `0.0.0.0:5000`

### GUI Client
```bash
python -m app.gui alice 127.0.0.1 5000
```
Replace `alice` with desired username.

### CLI Client
```bash
set USER=bob && set HOST=127.0.0.1 && set PORT=5000 && python run_client.py
```
On Linux/Mac: `export USER=bob && export HOST=127.0.0.1 && export PORT=5000 && python run_client.py`

## 📖 Usage Guide

### GUI Client Features
- **Send Message**: Type in the input field and press Enter or click "Send"
- **View Status**: Each message shows ✅ VALID or ❌ TAMPERED
- **Security Scores**: Real-time display of participant integrity scores
- **Regenerate Keys**: Click button to generate new RSA key pair
- **Clear Chat**: Remove chat history from display

### CLI Client Commands
- `message text` - Send a signed message
- `/keys` - Regenerate RSA key pair for current user
- `/scores` - Display security scores for all participants
- `/quit` - Disconnect and exit

### CLI Output Example
```
[alice] Hello, how are you?   [✅ VALID]
   Scores: alice: 100% | bob: 95%
[bob] I'm doing great!   [✅ VALID]
   Scores: alice: 100% | bob: 95%
⚠️  SECURITY ALERT: Message from bob failed verification!
[bob] tampered_message   [❌ TAMPERED/MODIFIED]
```

## 🔑 Key Management

### Key Storage
- **Location**: `keys/` directory
- **Format**: PEM-encoded RSA keys
- **Naming**: `{username}_private.pem` and `{username}_public.pem`

### Key Generation
- **Automatic**: Keys auto-generated on first connection if missing
- **Manual**: Use "Regenerate Keys" (GUI) or `/keys` command (CLI)
- **Size**: 2048-bit RSA (balances security and performance)

## 📊 Security Scoring

### Score Calculation
```
Security Score = (Valid Messages / Total Messages) × 100
```

### What It Tracks
- **Total Messages**: All messages received from a user
- **Mismatches**: Signatures that failed verification
- **Score**: Real-time percentage of message authenticity

### Persistent Storage
- **File**: `logs/security_scores.json`
- **Format**: JSON with per-user mismatch and message counts
- **Update**: Automatically updated on each message verification

## 📝 Logging

### Log Files
- **Activity Log**: `logs/activity.log` - All system events timestamped
- **Security Scores**: `logs/security_scores.json` - Mismatch tracking

### Log Events
- Key generation
- Connection/disconnection events
- Message send/receive operations
- Signature verification results
- Security alerts for tampered messages

## 🔒 Cryptography Details

### Signature Algorithm
- **Algorithm**: PKCS#1 v1.5 (RSA)
- **Hash Function**: SHA-256
- **Message Encoding**: UTF-8

### Verification Process
1. Sender hashes message with SHA-256
2. Signs hash with private key (RSA)
3. Signature serialized to hex string
4. Receiver verifies using sender's public key
5. Invalid signature triggers tamper alert

## 🧪 Testing Scenarios

### Test 1: Normal Communication
1. Start server
2. Launch two GUI clients (alice, bob)
3. Send messages back and forth
4. ✅ All messages show "VALID", scores at 100%

### Test 2: Message Tampering
1. Monitor network traffic
2. Intercept and modify a message
3. ❌ Signature fails, alert triggered
4. Score drops for that sender

### Test 3: Key Rotation
1. Send messages (observe 100% score)
2. Regenerate keys on receiver side
3. Old signatures fail to verify
4. Score drops then recovers as new messages verified

## 📚 Learning Outcomes

This application demonstrates:
- **RSA Cryptography**: Public-key cryptography fundamentals
- **Digital Signatures**: How they provide authenticity and non-repudiation
- **Network Programming**: TCP socket communication and broadcasting
- **Security Scoring**: Tracking user behavior and trust metrics
- **GUI Development**: Tkinter for cross-platform interfaces
- **Cryptographic Best Practices**: Key management, secure communication patterns

## 🛠️ Configuration

### Environment Variables (CLI Client)
- `HOST` - Server hostname (default: `127.0.0.1`)
- `PORT` - Server port (default: `5000`)
- `USER` - Username for this client (default: `alice`)

### Customization
- **Key Size**: Modify `bits=2048` in `crypto.py` (increase for higher security)
- **Server Bind**: Change `host="0.0.0.0"` in `run_server.py`
- **Buffer Size**: Adjust `recv(4096)` in `network.py` for message size limits

## 📦 Project Structure
```
digital_signature_messenger/
├── run_client.py              # CLI entry point
├── run_server.py              # Server entry point
├── requirement.txt            # Dependencies
├── README.MD                  # This file
├── app/
│   ├── __init__.py
│   ├── crypto.py             # RSA service (2048-bit)
│   ├── gui.py                # Tkinter GUI client
│   ├── network.py            # TCP server/client
│   └── utlis.py              # Logging & scoring
├── keys/                      # PEM key storage
└── logs/                      # Activity and scoring logs
```

## 🤝 Contributing

To extend this project:
1. **Add encryption**: Layer AES encryption on top for confidentiality
2. **Certificate chain**: Implement PKI with trusted CAs
3. **Message timestamps**: Add proof-of-timestamp
4. **Multi-channel**: Support different communication channels
5. **Web UI**: Migrate from Tkinter to Flask/React

## ⚠️ Security Considerations

**This is an educational project** and should not be used for production:
- No SSL/TLS encryption (messages visible on network)
- Keys stored unencrypted on disk
- No authentication before message acceptance
- No timestamp verification (replay attacks possible)
- Single-threaded TCP (DoS vulnerable)

For production use, integrate:
- TLS/SSL for transport encryption
- PKI with certificate authority
- Proper key storage (HSM/key vault)
- Message timestamps and expiry
- Rate limiting and DDoS protection

## 📄 License

Educational use - Free to use and modify for learning purposes.

---

**Created**: December 2025  
**Purpose**: Demonstrate RSA digital signatures in secure messaging systems
