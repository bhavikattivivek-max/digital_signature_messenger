# app/gui.py
import sys
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pathlib import Path
from app.network import ChatClient
from app.crypto import RSAService
from app.utlis import log, SecurityScorer, init_log

class ChatGUI:
    def __init__(self, username: str, host="127.0.0.1", port=5000):
        self.username = username
        self.host, self.port = host, port
        init_log()
        
        self.svc = RSAService(Path("keys"))
        self.svc.ensure_keys_exist(username)
        self.private_key = self.svc.load_private(username)
        self.scorer = SecurityScorer()
        self.client = ChatClient(host, port)

        self.root = tk.Tk()
        self.root.title(f"Digitally Signed Chat - {username}")
        self.root.geometry("900x600")

        # Title frame
        title_frame = ttk.Frame(self.root)
        title_frame.pack(fill="x", padx=8, pady=4)
        ttk.Label(title_frame, text=f"User: {username}", font=("Arial", 12, "bold")).pack(side="left")
        ttk.Label(title_frame, text="[Using RSA Digital Signatures for Message Authentication]", 
                 font=("Arial", 9, "italic")).pack(side="left", padx=20)

        # Chat display area
        self.text = scrolledtext.ScrolledText(self.root, height=20, width=100, state="disabled", wrap="word")
        self.text.pack(padx=8, pady=4, fill="both", expand=True)
        
        # Configure tags for styling
        self.text.tag_config("valid", foreground="green")
        self.text.tag_config("tampered", foreground="red", background="lightyellow")
        self.text.tag_config("system", foreground="blue", font=("Arial", 9, "italic"))

        # Security scores frame
        score_frame = ttk.LabelFrame(self.root, text="Security Scores", padding=4)
        score_frame.pack(fill="x", padx=8, pady=4)
        self.score_label = ttk.Label(score_frame, text="No messages yet", font=("Arial", 9))
        self.score_label.pack(anchor="w")

        # Bottom input frame
        bottom = ttk.Frame(self.root)
        bottom.pack(fill="x", padx=8, pady=8)

        ttk.Label(bottom, text="Message:").pack(side="left", padx=4)
        self.entry = ttk.Entry(bottom)
        self.entry.pack(side="left", fill="x", expand=True, padx=4)
        self.entry.bind("<Return>", self.send_msg)

        ttk.Button(bottom, text="Send", command=self.send_msg).pack(side="left", padx=2)
        ttk.Button(bottom, text="Regenerate Keys", command=self.gen_keys).pack(side="left", padx=2)
        ttk.Button(bottom, text="Clear Chat", command=self.clear_chat).pack(side="left", padx=2)

        # Status bar
        self.status_var = tk.StringVar(value="Connecting...")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief="sunken")
        status_bar.pack(fill="x", side="bottom")

        self.client.connect(self.on_receive)
        self.status_var.set(f"Connected to {host}:{port}")
        self._append_system(f"Connected as {username}")

    def gen_keys(self):
        """Generate new RSA key pair"""
        self.svc.generate_keys(self.username)
        self.private_key = self.svc.load_private(self.username)
        messagebox.showinfo("Keys Generated", f"New 2048-bit RSA key pair generated for {self.username}")
        self._append_system("[SYSTEM] Keys regenerated")
        log(f"Keys regenerated for {self.username}")

    def clear_chat(self):
        """Clear chat window"""
        self.text.config(state="normal")
        self.text.delete(1.0, "end")
        self.text.config(state="disabled")

    def on_receive(self, env: dict):
        """Handle received message with signature verification"""
        sender = env.get("sender", "Unknown")
        msg = env.get("message", "")
        sig = env.get("signature", "")
        
        if sender == self.username:
            return  # Don't display own messages from broadcast
        
        try:
            pub = self.svc.load_public(sender)
            is_valid = self.svc.verify(msg, sig, pub)
            
            if is_valid:
                self.scorer.record_valid(sender)
                status_tag = "valid"
                status_text = "✅ VALID"
            else:
                self.scorer.record_mismatch(sender)
                status_tag = "tampered"
                status_text = "❌ TAMPERED/MODIFIED"
                messagebox.showwarning("Security Alert", f"Message from {sender} failed verification!")
            
            display = f"[{sender}] {msg}   [{status_text}]\n"
            self._append(display, tag=status_tag)
            self.update_scores()
            log(f"Received from {sender}: {msg[:50]} - Status: {status_text}")
            
        except Exception as e:
            self._append_system(f"[ERROR receiving from {sender}]: {str(e)}")
            log(f"Error verifying message from {sender}: {e}")

    def send_msg(self, event=None):
        """Send and sign message"""
        msg = self.entry.get().strip()
        if not msg:
            return
        
        try:
            sig = self.svc.sign(msg, self.private_key)
            env = {"sender": self.username, "message": msg, "signature": sig}
            self.client.send(env)
            
            self._append(f"[You] {msg}   [Signed]\n", tag="valid")
            self.entry.delete(0, "end")
            self.status_var.set("Message sent")
            log(f"Sent by {self.username}: {msg}")
            
        except Exception as e:
            messagebox.showerror("Send Error", f"Failed to send message: {e}")
            log(f"Error sending message: {e}")

    def update_scores(self):
        """Update security scores display"""
        all_scores = self.scorer.get_all_scores()
        if not all_scores:
            self.score_label.config(text="No messages yet")
            return
        
        score_text = " | ".join(
            f"{user}: {data['score']:.1f}% ({data['mismatches']}/{data['total_messages']})"
            for user, data in sorted(all_scores.items())
        )
        self.score_label.config(text=score_text)

    def _append(self, line: str, tag: str = None):
        """Append message to chat with optional tag"""
        self.text.config(state="normal")
        if tag:
            self.text.insert("end", line, tag)
        else:
            self.text.insert("end", line)
        self.text.see("end")
        self.text.config(state="disabled")

    def _append_system(self, line: str):
        """Append system message"""
        self._append(line + "\n", tag="system")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    # Usage: python -m app.gui alice 127.0.0.1 5000
    username = sys.argv[1] if len(sys.argv) > 1 else "alice"
    host = sys.argv[2] if len(sys.argv) > 2 else "127.0.0.1"
    port = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    ChatGUI(username, host, port).run()