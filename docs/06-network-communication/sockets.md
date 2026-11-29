# Socket API, TCP/UDP, klient i serwer


Socket (gniazdo) to punkt końcowy komunikacji między procesami, może być lokalny lub sieciowy. IPC (Inter-Process Communication) obejmuje mechanizmy komunikacji procesów. W sieci IP punkt końcowy jest opisywany przez adres i port, TCP zapewnia strumień z kontrolą dostarczenia i kolejności; UDP przesyła datagramy bez gwarancji dostarczenia/kolejności. Połączenie TCP identyfikują adresy i porty obu stron; klient inicjuje connect, serwer bind/listen/accept. Przykład: przeglądarka jako klient łączy się z serwerem webowym. Po zamknięciu gniazda zasoby zostają zwolnione.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    S->>S: socket / bind / listen
    C->>S: connect
    S->>S: accept
    C->>S: sendall(bytes)
    S->>C: recv / sendall(bytes)
    C->>C: close
    S->>S: close connection + listener
```

| API | Działanie |
|---|---|
| `socket.socket(socket.AF_INET, socket.SOCK_STREAM)` | IPv4 TCP, domyślne argumenty socket() |
| `AF_INET6` | IPv6 |
| `SOCK_DGRAM` | Datagramy, typowo UDP |
| `bind((ip, port))` | Przypisuje lokalny adres i port |
| `listen(backlog)` | Tworzy kolejkę oczekujących połączeń TCP |
| `accept()` | Blokująco zwraca (nowe gniazdo, adres klienta) |
| `connect((ip, port))` | Aktywnie inicjuje połączenie do serwera |
| `close()` | Zamyka uchwyt gniazda |
| `settimeout(seconds)` | Ogranicza oczekiwanie operacji |
| `send(data)` | Wysyła część lub całość bytes, zwraca liczbę bajtów |
| `sendall(data)` | Wysyła wszystkie bajty albo zgłasza wyjątek |
| `recv(n)` | Odbiera do n bajtów, `b''` oznacza EOF TCP |

`0.0.0.0` w bind oznacza wszystkie lokalne interfejsy IPv4, a `127.0.0.1` loopback. Adres przekazywany jako krotka `(str, int)`; `listen(4)` nie jest łącznym limitem 4 klientów, tylko backlog. `accept` blokuje do połączenia, chyba że ustawiono timeout/non-blocking. Gniazdo zaakceptowane służy do komunikacji, listener do dalszego accept. Błędy: ConnectionRefusedError gdy brak listenera lub aktywna odmowa, TimeoutError gdy brak odpowiedzi, OSError gdy port zajęty lub brak uprawnień. Testuj w odizolowanej sieci.

```python
# server.py
import socket
with socket.socket() as mysocket:
    mysocket.bind(('127.0.0.1', 1334))
    mysocket.listen(1)
    print('waiting for connection...')
    c, addr = mysocket.accept()
    with c:
        print('client that connected details are -> {}'.format(addr))
```

```python
# client.py
import socket
try:
    with socket.socket() as mysocket:
        mysocket.settimeout(5)
        mysocket.connect(('127.0.0.1', 1334))
except OSError as error:
    print(error)
```

W przykładach występują porty 1334, 1335, 4444, 4321, 45000, 50000. Port po obu stronach musi odpowiadać listenerowi, IP klienta i port źródłowy mogą się zmieniać.

## Netcat

Netcat (`nc`, `netcat`) to narzędzie CLI do TCP/UDP, testowania łączności, nasłuchu i przesyłania danych. Może działać jako klient lub serwer; zależnie od implementacji różnią się flagi. `-l` listen, `-v` verbose, `-p` port, `-n` nie wykonuje DNS, `-u` UDP (uzupełnienie). Polecenia używane do lokalnych testów:

```bash
ip a
netcat -v 127.0.0.1 1334
nc -lvp 1335
nc -lvp 50000
```

Uruchamiaj listener w jednym terminalu, klient w drugim. W labie między własnymi VM stosuje się np. 10.0.0.10 i 10.0.0.5. `inverse host lookup failed: Unknown host` odnosi się do reverse DNS, nie dowodzi błędu TCP. Jeśli nie ma połączenia, sprawdź adres, trasę, ping, zaporę, bind i port; nie wyłączaj globalnie firewalla. 


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-06-LS1 — Server Socket](../labs/py-06-ls1.md)
- [PY-06-LS2 — Client Socket](../labs/py-06-ls2.md)
- [PY-06-LS3 — Test Communication](../labs/py-06-ls3.md)
- [PY-06-LS4 — Login](../labs/py-06-ls4.md)
