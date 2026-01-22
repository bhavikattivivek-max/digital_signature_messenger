# Digital Signature Messenger - Complete Usage Guide

## Installation

### Step 1: Install Dependencies
```bash
cd digital_signature_messenger
pip install -r requirement.txt
```

### Step 2: Verify Installation
```bash
python -c "from Crypto.PublicKey import RSA; print('✓ pycryptodome installed')"
```

## Running the Application

### Option A: GUI Chat (Recommended for Learning)

#### Terminal 1 - Start Server
```bash
python run_server.py
```
Expected output:
```
Server listening on 0.0.0.0:5000
```

#### Terminal 2 - Launch Alice's GUI
```bash
python -m app.gui alice 127.0.0.1 5000
```

#### Terminal 3 - Launch Bob's GUI
```bash
python -m app.gui bob 127.0.0.1 5000
```

Both windows will open showing:
- Connected status
- Chat message area with color-coded verification status
- Real-time security scores
- Input field for typing messages

### Option B: CLI Chat (Terminal-Based)

#### Terminal 1 - Start Server
```bash
python run_server.py
```

#### Terminal 2 - Alice's CLI Client
```bash
set USER=alice && set HOST=127.0.0.1 && set PORT=5000 && python run_client.py
```

#### Terminal 3 - Bob's CLI Client
```bash
set USER=bob && set HOST=127.0.0.1 && set PORT=5000 && python run_client.py
```

### Option C: Mixed Mode (GUI + CLI)

You can run any combination of GUI and CLI clients together since they use the same network protocol.

## Interaction Examples

### Example 1: Normal Conversation (GUI)
1. In Alice's window, type: "Hello Bob, how are you?"
2. Press Enter or click "Send"
3. In Bob's window, you see: `[alice] Hello Bob, how are you?   [✅ VALID]`
4. Alice sees her own message: `[You] Hello Bob, how are you?   [Signed]`
5. Both windows show updated scores: "alice: 100% (0/1) | bob: 100% (0/1)"

### Example 2: Using CLI Commands
```
> /scores
Security Scores:
  alice: 100% (0 mismatches / 1 total)
  bob: 100% (0 mismatches / 2 total)
```

### Example 3: Regenerating Keys
```
> /keys
✅ New RSA keys generated.

> Type a new message...
```
The new message will be signed with the new private key.

### Example 4: Monitoring for Tampering
If somehow a message is modified in transit (unlikely without network attack):
```
[charlie] This message was modified   [❌ TAMPERED/MODIFIED]
⚠️  SECURITY ALERT: Message from charlie failed verification!
```
Charlie's score drops reflecting the failed verification.

## Understanding the Security Scores

### Score Components (Shown as: "alice: 100% (0 mismatches / 5 total)")

| Component | Meaning |
|-----------|---------|
| `100%` | Security Score (valid messages / total messages × 100) |
| `0 mismatches` | Number of signature verification failures |
| `5 total` | Total messages received from this user |

### Score Interpretation
- **100% Score**: All messages from this user have valid signatures
- **75% Score**: 3 out of 4 messages were valid (1 tampering/key mismatch)
- **50% Score**: Only half the messages were valid
- **Below 50%**: User has significant tampering or synchronization issues

### Why Scores Matter
1. **Trust Tracking**: Identifies users with frequent signature mismatches
2. **Key Mismatch Detection**: If a user regenerates keys, old signatures fail until new messages arrive
3. **Tamper Detection**: Multiple failures indicate possible man-in-the-middle attacks
4. **Audit Trail**: Persistent storage in `logs/security_scores.json` for investigation

## File Management

### Auto-Generated Files

#### Keys Directory
```
keys/
├── alice_private.pem       # Alice's private key (keep secret!)
├── alice_public.pem        # Alice's public key (share with others)
├── bob_private.pem
├── bob_public.pem
├── charlie_private.pem
└── charlie_public.pem
```

#### Logs Directory
```
logs/
├── activity.log            # Timestamped log of all events
└── security_scores.json    # Persistent score tracking
```

### Viewing Logs

#### Activity Log
```bash
# View last 20 lines
type logs\activity.log | tail -20
```

Example entries:
```
2025-12-17T10:30:45.123456 Server listening on 0.0.0.0:5000
2025-12-17T10:30:50.234567 Client connected: ('127.0.0.1', 54321)
2025-12-17T10:30:55.345678 Server received from alice: Hello Bob!
2025-12-17T10:31:00.456789 Received from alice: Hello Bob! - Status: ✅ VALID
```

#### Security Scores
```bash
type logs\security_scores.json
```

Example:
```json
{
  "alice": {
    "mismatches": 0,
    "total_messages": 5
  },
  "bob": {
    "mismatches": 1,
    "total_messages": 6
  }
}
```

## GUI Button Functions

| Button | Function |
|--------|----------|
| **Send** | Send the typed message with signature |
| **Regenerate Keys** | Generate new 2048-bit RSA key pair |
| **Clear Chat** | Remove all messages from display (logs preserved) |

## CLI Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `message text` | Send signed message | `Hello, this is my message` |
| `/keys` | Generate new RSA key pair | `/keys` |
| `/scores` | Display security scores | `/scores` |
| `/quit` | Disconnect and exit | `/quit` |

## Troubleshooting

### Issue: "Connection refused" error
**Cause**: Server not running
**Solution**:
```bash
# Terminal 1: Start server
python run_server.py

# Then start clients in other terminals
```

### Issue: "Failed to load public key" error
**Cause**: Other user's keys don't exist yet
**Solution**: First user must send at least one message so their keys are generated
```bash
# In alice's client, send: Hello
# Now bob can verify alice's signature and her keys are available
```

### Issue: Score drops after regenerating keys
**Cause**: Old signatures fail with new public key
**Solution**: This is expected behavior. Score recovers as new messages arrive with new signatures.

### Issue: Messages not appearing in other client
**Cause**: Network issue or client not connected
**Solution**:
1. Check that server is running: `python run_server.py`
2. Verify correct IP/port in client launch
3. Check Windows Firewall: Allow Python through it

### Issue: "Port 5000 already in use"
**Cause**: Another server already running
**Solution**:
```bash
# Find and close existing process
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Or use different port
python run_server.py  # Server on 5000
python -m app.gui alice 127.0.0.1 5001  # Client on different port
```

## Advanced Usage

### Using Different Network Interfaces

#### Connect from Another Machine
Machine A (Server):
```bash
python run_server.py
```

Machine B (Client) - use Machine A's IP:
```bash
set HOST=192.168.1.100 && python -m app.gui alice 192.168.1.100 5000
```

### Monitoring Messages in Real-Time

```bash
# Keep activity log open in one terminal
type logs\activity.log

# In another terminal, send messages
python -m app.gui alice 127.0.0.1 5000
```

### Stress Testing

Create multiple clients:
```bash
# Terminal 2
set USER=alice && python run_client.py

# Terminal 3
set USER=bob && python run_client.py

# Terminal 4
set USER=charlie && python run_client.py

# Terminal 5
set USER=diana && python run_client.py
```

Each user can send messages and see them broadcast to all others with verification.

## Performance Considerations

### Message Size Limits
- TCP buffer: 4KB per receive
- Long messages are split across multiple buffers
- Recommended max message: < 1000 characters

### Network Latency
- Local network: < 1ms delay
- Internet: Varies by connection quality
- Verification adds ~1ms per message

### CPU Usage
- RSA 2048-bit signing: ~10-50ms per message
- Verification: ~5-30ms per message
- Not recommended for extremely high-frequency messaging

## Extending the Application

### Adding Encryption (Bonus)
To add AES encryption on top of signatures:
1. Install: `pip install pycryptodome`
2. In `crypto.py`, add `Cipher_AES` methods
3. Encrypt message after signing, decrypt before verifying

### Adding User Authentication
1. Add username/password in `network.py`
2. Verify user identity before accepting messages
3. Reject messages from unregistered users

### Adding Message Timestamps
1. Import `datetime` in `network.py`
2. Add timestamp to message envelope
3. Reject messages older than threshold

## References

### Cryptography Concepts
- **RSA**: Asymmetric encryption with public/private keys
- **PKCS#1 v1.5**: Standard for RSA signatures
- **SHA-256**: Cryptographic hash function
- **Digital Signature**: Proof of message authenticity and sender identity

### File Formats
- **PEM**: Privacy Enhanced Mail - ASCII encoding of cryptographic keys
- **JSON**: Human-readable data format for configuration and logs

### Network Protocols
- **TCP/IP**: Reliable message delivery over network
- **Broadcast**: Server relays messages to all connected clients

---

**For Questions or Issues**: Check README.MD for project overview and architecture details.
