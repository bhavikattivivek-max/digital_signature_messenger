# run_server.py
from app.network import ChatServer
from app.utlis import init_log, log

if __name__ == "__main__":
    init_log()
    srv = ChatServer(host="0.0.0.0", port=5000)
    srv.start(on_receive=lambda env: log(f"on_receive: {env.get('sender')} -> {env.get('message')[:50]}"))
    print("Server running on 0.0.0.0:5000. Press Ctrl+C to stop.")
    import time
    while True:
        time.sleep(1)