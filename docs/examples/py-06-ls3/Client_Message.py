import socket
with socket.socket() as sock:
    sock.connect(('127.0.0.1', 45000))
    print(sock.recv(2048).decode())
    sock.sendall('Thanks!'.encode())
