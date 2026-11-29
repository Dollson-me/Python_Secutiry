# Server_Echo.py — demonstracja wyłącznie na localhost
import socket
with socket.socket() as s:
    s.bind(('127.0.0.1', 4321))
    s.listen(1)
    conn, addr = s.accept()
    with conn, conn.makefile('rwb') as stream:
        stream.write(b'Username: \n'); stream.flush()
        user = stream.readline().decode().strip()
        stream.write(b'Password: \n'); stream.flush()
        password = stream.readline().decode().strip()
        stream.write(b'OK\n' if (user, password) == ('demo', 'demo') else b'DENIED\n')
        stream.flush()
