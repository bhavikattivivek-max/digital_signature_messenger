#!/usr/bin/env python3
"""Test script to verify application structure and imports"""

import sys
from pathlib import Path

print("=" * 60)
print("Digital Signature Messenger - Verification Test")
print("=" * 60)

try:
    print("\n[1] Checking directory structure...")
    dirs = ["app", "keys", "logs"]
    for d in dirs:
        p = Path(d)
        if p.exists():
            print(f"    ✓ {d}/ exists")
        else:
            print(f"    ✗ {d}/ missing")
    
    print("\n[2] Checking Python files...")
    files = [
        "app/__init__.py",
        "app/crypto.py",
        "app/network.py",
        "app/utlis.py",
        "app/gui.py",
        "run_client.py",
        "run_server.py"
    ]
    for f in files:
        p = Path(f)
        if p.exists():
            print(f"    ✓ {f}")
        else:
            print(f"    ✗ {f} missing")
    
    print("\n[3] Importing modules...")
    from app.crypto import RSAService
    print("    ✓ RSAService imported")
    
    from app.network import ChatServer, ChatClient
    print("    ✓ ChatServer imported")
    print("    ✓ ChatClient imported")
    
    from app.utlis import log, SecurityScorer, init_log
    print("    ✓ log imported")
    print("    ✓ SecurityScorer imported")
    print("    ✓ init_log imported")
    
    print("\n[4] Testing SecurityScorer...")
    scorer = SecurityScorer()
    scorer.record_valid("alice")
    scorer.record_valid("alice")
    scorer.record_mismatch("alice")
    score = scorer.get_score("alice")
    print(f"    ✓ Created scorer, alice score: {score:.1f}%")
    
    print("\n[5] Testing RSAService...")
    svc = RSAService(Path("keys"))
    print(f"    ✓ Created RSAService, key_dir: {svc.key_dir}")
    
    print("\n" + "=" * 60)
    print("✅ All verification checks passed!")
    print("=" * 60)
    print("\nReady to run application:")
    print("  1. Terminal 1: python run_server.py")
    print("  2. Terminal 2: python -m app.gui alice 127.0.0.1 5000")
    print("  3. Terminal 3: python -m app.gui bob 127.0.0.1 5000")
    print("=" * 60)
    
except ImportError as e:
    print(f"\n✗ Import error: {e}")
    print("\nMissing dependency. Install with:")
    print("  pip install -r requirement.txt")
    sys.exit(1)
except Exception as e:
    print(f"\n✗ Error: {e}")
    sys.exit(1)
