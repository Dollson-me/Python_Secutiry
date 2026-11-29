import socket
with socket.socket() as my_sock:
    my_sock.bind(('0.0.0.0', 4444))
    my_sock.listen(1)
    connection, address = my_sock.accept()
    with connection:
        print('Connected:', address)
