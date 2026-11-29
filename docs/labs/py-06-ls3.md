# PY-06-LS3 — Test Communication

**Przewidywany czas:** 15 - 25 min.

## Zadanie i instrukcja wykonania

### Task 1 — Server Message

Utwórz plik `Server_Message.py`. Import socket, utwórz gniazdo, bind, listen, accept, prześlij zakodowane `Welcome to the server!`, odbierz do 2048 bajtów, decode, print i zamknij.

### Task 2 — Client Message

Utwórz `Client_Message.py`; połącz do 127.0.0.1:45000, odbierz wiadomość i wypisz; odpowiedz `Thanks!` jako bytes. Najpierw uruchom serwer, potem klienta.

## Rozwiązanie

```python
# Server_Message.py
import socket
with socket.socket() as sock:
    sock.bind(('127.0.0.1', 45000))
    sock.listen(1)
    conn, addr = sock.accept()
    with conn:
        conn.sendall('Welcome to the server!'.encode())
        print(conn.recv(2048).decode())
```

## Wyniki, wyjaśnienia i uwagi

Klient (`Client_Message.py`):

```python
import socket
with socket.socket() as sock:
    sock.connect(('127.0.0.1', 45000))
    print(sock.recv(2048).decode())
    sock.sendall('Thanks!'.encode())
```

Instrukcja podaje 4444, kod 45000; wybrano 45000 po obu stronach. Usunięto błędny `conn.send(str)` przed encode i poprawiono `socket.connect` na metodę obiektu. `sendall` wysyła wszystkie bajty albo zgłasza wyjątek. Wynik klienta: Welcome to the server!; serwera: Thanks!.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Network Communication](../06-network-communication/index.md)

## Kod do pobrania / uruchomienia

- [`Server_Message.py`](../examples/py-06-ls3/Server_Message.py)
- [`Client_Message.py`](../examples/py-06-ls3/Client_Message.py)
