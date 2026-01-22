# run_client.py
import os
from pathlib import Path
from app.network import ChatClient
from app.crypto import RSAService
from app.utlis import log, SecurityScorer, init_log

HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "5000"))
USERNAME = os.environ.get("USER", "alice")

init_log()
svc = RSAService(Path("keys"))
svc.ensure_keys_exist(USERNAME)
priv = svc.load_private(USERNAME)
scorer = SecurityScorer()

def on_receive(env: dict):
    sender = env.get("sender", "Unknown")
    msg = env.get("message", "")
    sig = env.get("signature", "")
    
    if sender == USERNAME:
        return  # Skip own messages
    
    try:
        pub = svc.load_public(sender)
        ok = svc.verify(msg, sig, pub)
        
        if ok:
            scorer.record_valid(sender)
            status = "✅ VALID"
        else:
            scorer.record_mismatch(sender)
            status = "❌ TAMPERED/MODIFIED"
            print(f"\n⚠️  SECURITY ALERT: Message from {sender} failed verification!")
        
        # Display all scores
        all_scores = scorer.get_all_scores()
        score_str = " | ".join(f"{u}: {d['score']:.0f}%" for u, d in sorted(all_scores.items()))
        
        print(f"[{sender}] {msg}   [{status}]")
        if score_str:
            print(f"   Scores: {score_str}")
        
        log(f"recv {sender} '{msg}' status={status}")
    except Exception as e:
        print(f"[ERROR] Failed to verify message from {sender}: {e}")
        log(f"Error verifying {sender}: {e}")

# run_client.py
import os
from pathlib import Path
from app.network import ChatClient
from app.crypto import RSAService
from app.utlis import log, SecurityScorer, init_log
from app.gui import ChatGUI

HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "5000"))
USERNAME = os.environ.get("USER", "alice")

init_log()
svc = RSAService(Path("keys"))
svc.ensure_keys_exist(USERNAME)
priv = svc.load_private(USERNAME)
scorer = SecurityScorer()

def on_receive(env: dict):
    sender = env.get("sender", "Unknown")
    msg = env.get("message", "")
    sig = env.get("signature", "")
    
    if sender == USERNAME:
        return  # Skip own messages
    
    try:
        pub = svc.load_public(sender)
        ok = svc.verify(msg, sig, pub)
        
        if ok:
            scorer.record_valid(sender)
            status = "✅ VALID"
        else:
            scorer.record_mismatch(sender)
            status = "❌ TAMPERED/MODIFIED"
            print(f"\n⚠️  SECURITY ALERT: Message from {sender} failed verification!")
        
        # Display all scores
        all_scores = scorer.get_all_scores()
        score_str = " | ".join(f"{u}: {d['score']:.0f}%" for u, d in sorted(all_scores.items()))
        
        print(f"[{sender}] {msg}   [{status}]")
        if score_str:
            print(f"   Scores: {score_str}")
        
        log(f"recv {sender} '{msg}' status={status}")
    except Exception as e:
        print(f"[ERROR] Failed to verify message from {sender}: {e}")
        log(f"Error verifying {sender}: {e}")

if __name__ == "__main__":
    gui = ChatGUI(USERNAME, HOST, PORT)
    gui.run()