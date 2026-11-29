# Wysyłanie, odbieranie i echo communication


Python 3 `send()` i `sendall()` oczekują bytes. `encode()` przekształca tekst w bajty (domyślnie UTF-8), `decode()` przywraca tekst. To nie jest szyfrowanie; TCP bez TLS przesyła treść jawnie. Netcat wyświetla bajty jako znaki w terminalu, nie zapewnia automatycznego szyfrowania. `recv(2048)` daje maksymalnie 2048 bajtów, może dać mniej nawet jeśli reszta nadejdzie później; nie jest to rozmiar okna TCP ani granica wiadomości. W strumieniu nie istnieją granice pojedynczego send. `recv()==b''` oznacza koniec strumienia. Nie należy dekodować fragmentu UTF-8, jeśli znak może być podzielony między dwa odczyty.

```python
# client: przykład przesłania wiadomości do Netcat na porcie 1335
import socket
with socket.socket() as mysocket:
    mysocket.connect(('127.0.0.1', 1335))
    mysocket.sendall("hello,I'm the client".encode())
```

Serwer odbiera dane przez zaakceptowane gniazdo `c`, klient przez swoje `mysocket`. Przykład odbierania większej wiadomości: historyczna demonstracja używa bufora 5 bajtów, a tekst `hello,Im the client` ma 19 bajtów. Przyjmowanie krótkiego odczytu jako końca wiadomości jest błędne. Poniższe uzupełnienie czyta aż do EOF (klient musi zakończyć wysyłanie, np. `shutdown(socket.SHUT_WR)`).

```python
import socket
with socket.socket() as mysocket:
    mysocket.bind(('127.0.0.1', 1334))
    mysocket.listen(1)
    c, addr = mysocket.accept()
    with c:
        data = bytearray()
        while True:
            packet = c.recv(5)
            if not packet:
                break
            data.extend(packet)
        print('full data ->', data.decode('utf-8'))
```

Alternatywy framing: separator (np. `\n`), nagłówek długości, protokół o jawnej strukturze; limituj rozmiar i ustaw timeout.

## Echo / chat

Pętla utrzymuje połączenie; jeśli serwer wysyła jako pierwszy, klient powinien najpierw odbierać, inaczej obie strony mogą czekać. W ćwiczeniu słowo `exit` przerywa rozmowę, obie strony zamykają gniazda. Poniżej samodzielna wersja z delimitacją wierszy, aby uniknąć problemu krótkiego recv. Uruchom jako dwa pliki, najpierw serwer. 

```python
# echo_server.py
import socket
with socket.socket() as s:
    s.bind(('127.0.0.1', 50000))
    s.listen(1)
    c, addr = s.accept()
    with c, c.makefile('rwb') as stream:
        while True:
            message = input('server: ')
            stream.write((message + '\n').encode()); stream.flush()
            if message == 'exit':
                break
            data = stream.readline()
            if not data or data.decode().strip() == 'exit':
                break
            print('client:', data.decode().strip())
```

```python
# echo_client.py
import socket
with socket.create_connection(('127.0.0.1', 50000), timeout=10) as s:
    s.settimeout(None)
    with s.makefile('rwb') as stream:
        while True:
            data = stream.readline()
            if not data or data.decode().strip() == 'exit':
                break
            print('server:', data.decode().strip())
            message = input('client: ')
            stream.write((message + '\n').encode()); stream.flush()
            if message == 'exit':
                break
```

Echo może również oznaczać automatyczne zwracanie odebranej treści; tutaj jest to dwukierunkowy chat. Do prawdziwego logowania stosuj sprawdzony protokół i szyfrowanie, nie własny jawny dialog socketowy. W razie problemu przechwytuj OSError/TimeoutError, zamykaj zasoby i loguj kontekst. 


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-06-LS1 — Server Socket](../labs/py-06-ls1.md)
- [PY-06-LS2 — Client Socket](../labs/py-06-ls2.md)
- [PY-06-LS3 — Test Communication](../labs/py-06-ls3.md)
- [PY-06-LS4 — Login](../labs/py-06-ls4.md)
