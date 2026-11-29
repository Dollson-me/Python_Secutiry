import socket
import time
with socket.socket() as sock:
    sock.connect(('10.0.0.5', 4444))
    time.sleep(5)
