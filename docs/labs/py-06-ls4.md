# PY-06-LS4 — Login

**Przewidywany czas:** 20-30 min.

## Zadanie i instrukcja wykonania

1. Utwórz `Server_Echo.py`, zaimportuj socket, utwórz obiekt s, bind, listen(1), accept.
2. Serwer ma poprosić klienta o login i hasło, porównać wartości z testowymi i odpowiedzieć. W ćwiczeniu podano port 4444, natomiast zrzut kodu 4321.
3. Użyj poniższego lokalnego przykładu demonstracyjnego; uruchom serwer, następnie klienta.

## Rozwiązanie

```python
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
```

## Wyniki, wyjaśnienia i uwagi

Klient demonstracyjny:

```python
import socket
with socket.create_connection(('127.0.0.1', 4321)) as sock, sock.makefile('rwb') as stream:
    for value in ('demo', 'demo'):
        print(stream.readline().decode().strip())
        stream.write((value + '\n').encode()); stream.flush()
    print(stream.readline().decode().strip())
```

Instrukcja kończy się na accept(). Dalszy dialog jest uzupełnieniem autorskim. Nie używaj prawdziwych poświadczeń; TCP nie zapewnia szyfrowania ani bezpiecznego uwierzytelniania.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Network Communication](../06-network-communication/index.md)

## Kod do pobrania / uruchomienia

- [`Server_Echo.py`](../examples/py-06-ls4/Server_Echo.py)
- [`Client_Echo.py`](../examples/py-06-ls4/Client_Echo.py)
