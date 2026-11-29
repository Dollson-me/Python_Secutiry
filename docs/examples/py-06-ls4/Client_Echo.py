import socket
with socket.create_connection(('127.0.0.1', 4321)) as sock, sock.makefile('rwb') as stream:
    for value in ('demo', 'demo'):
        print(stream.readline().decode().strip())
        stream.write((value + '\n').encode()); stream.flush()
    print(stream.readline().decode().strip())
