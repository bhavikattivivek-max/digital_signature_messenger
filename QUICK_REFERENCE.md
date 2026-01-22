# 🚀 Quick Reference - Digital Signature Messenger

## ⚡ 30-Second Quickstart

### Prerequisites
```bash
pip install pycryptodome
```

### Terminal 1 - Start Server
```bash
python run_server.py
```

### Terminal 2 - User Alice (GUI)
```bash
python -m app.gui alice 127.0.0.1 5000
```

### Terminal 3 - User Bob (GUI)
```bash
python -m app.gui bob 127.0.0.1 5000
```

**Done!** Type messages in either window to see them appear signed and verified.

---

## 📋 Command Reference

### GUI Features
| Action | How |
|--------|-----|
| Send message | Type + Enter or click Send |
| Verify status | ✅ Green = Valid, ❌ Red = Tampered |
| View scores | See bottom panel (user: X% (mismatches/total)) |
| New keys | Click "Regenerate Keys" button |
| Clear chat | Click "Clear Chat" button |

### CLI Commands
```
> Hello world          # Send message
> /keys                # Generate new RSA keys
> /scores              # Show security scores
> /quit                # Exit
```

---

## 🔐 What's Happening

1. **User sends message** → Signed with private key
2. **Server receives** → Broadcasts to all clients
3. **Other users receive** → Signature verified with sender's public key
4. **Status shown** → ✅ if valid, ❌ if modified
5. **Score updated** → Tracks authentication reliability per user

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `app/crypto.py` | RSA signing/verification |
| `app/network.py` | TCP server/client |
| `app/gui.py` | Chat interface |
| `logs/activity.log` | Event log |
| `logs/security_scores.json` | Integrity tracking |
| `keys/*.pem` | RSA key storage |

---

## 🔑 Key Concepts

### Security Score
```
Formula: (Valid Messages / Total Messages) × 100

Example:
  bob: 95% (1 mismatch / 20 total)
  = 19 valid, 1 tampered out of 20 messages
```

### Message Signing Process
```
Message → Hash (SHA-256) → Sign (RSA private key) → Send
```

### Verification Process
```
Received Message → Hash (SHA-256) → Verify (RSA public key) → ✅/❌
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Connection refused" | Start server first: `python run_server.py` |
| "No module Crypto" | Install: `pip install pycryptodome` |
| "Port already in use" | Close other instances or use different port |
| Messages not appearing | Check both clients connected to same server:port |
| Score shows 0% | Regenerate keys on receiver side, wait for new messages |

---

## 📊 Example Session

```
=== Terminal 1: Server ===
Server listening on 0.0.0.0:5000

=== Terminal 2: Alice ===
Connected as alice
> Hello Bob!
[You] Hello Bob!   [Signed]

=== Terminal 3: Bob ===
Connected as bob
[alice] Hello Bob!   [✅ VALID]
   Scores: alice: 100% (0/1)

> How are you?
[You] How are you?   [Signed]

=== Back to Alice ===
[bob] How are you?   [✅ VALID]
   Scores: alice: 100% (0/1) | bob: 100% (0/1)
```

---

## 🎓 Learning Path

**Beginner**
- [ ] Run the application
- [ ] Send messages between users
- [ ] Observe verification status (✅/❌)
- [ ] Check security scores

**Intermediate**
- [ ] Regenerate keys and observe score changes
- [ ] Review logs in `logs/activity.log`
- [ ] Examine keys in `keys/` directory
- [ ] Use CLI commands (/keys, /scores)

**Advanced**
- [ ] Read source code in `app/*.py`
- [ ] Modify security score calculation
- [ ] Add message encryption on top
- [ ] Implement certificate validation
- [ ] Add timestamp verification

---

## 📖 Documentation

- **README.MD** - Full project overview
- **USAGE_GUIDE.md** - Detailed usage instructions
- **IMPLEMENTATION_SUMMARY.md** - Technical details

---

## ✅ Verification

Run this to verify everything is working:
```bash
python test_setup.py
```

Expected output:
```
✅ All verification checks passed!
Ready to run application:
  1. Terminal 1: python run_server.py
  2. Terminal 2: python -m app.gui alice 127.0.0.1 5000
  3. Terminal 3: python -m app.gui bob 127.0.0.1 5000
```

---

## 🔐 Security Concepts Demonstrated

✅ **Authentication** - Prove you are who you claim  
✅ **Non-Repudiation** - Can't deny sending a message  
✅ **Integrity** - Detect if message was modified  
✅ **Trust Tracking** - Score per user reliability  

---

**That's it!** Start with the 30-second quickstart above. 🚀
