# Server_Message.py
import socket
with socket.socket() as sock:
    sock.bind(('127.0.0.1', 45000))
    sock.listen(1)
    conn, addr = sock.accept()
    with conn:
        conn.sendall('Welcome to the server!'.encode())
        print(conn.recv(2048).decode())
