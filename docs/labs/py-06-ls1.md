# PY-06-LS1 — Server Socket

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

### Task 1 — Server Socket Creation

1. PyCharm → File → New Project; nazwij projekt; wybierz interpreter (ćwiczeniowe opcje Inherit global site-packages i Make available to all projects). Utwórz Server.py.
2. Import socket, utwórz socket.socket(), bind do `0.0.0.0:4444` (wszystkie interfejsy), listen(1), accept zapisując `connection, address`, zamknij socket, uruchom plik.

### Task 2 — Test z Kali Linux

1. VirtualBox → Machine → New; nazwa Kali Linux, Linux 64-bit, RAM 2048 MB.
2. Create a virtual hard disk now → VHD → Dynamically allocated → 50 GB (alternatywnie 20 GB).
3. Settings → Storage → Optical drive → wybierz `Kali-linux-2019.3-amd64.iso`. Wybierz Live podczas startu.
4. Sieć w ćwiczeniu jest Bridged Adapter; do własnego homelabu użyj izolowanej sieci host-only/Internal z adresami w jednej podsieci.
5. Otwórz terminal, uruchom `netcat -v 10.0.0.10 4444` (podstaw adres własnego serwera). Wynik `4444 (?) open`; inverse host lookup failed nie oznacza braku połączenia.

## Rozwiązanie

```python
import socket
with socket.socket() as my_sock:
    my_sock.bind(('0.0.0.0', 4444))
    my_sock.listen(1)
    connection, address = my_sock.accept()
    with connection:
        print('Connected:', address)
```

## Wyniki, wyjaśnienia i uwagi

listen(1) określa backlog, nie całkowity limit klientów. Zamknięto również zaakceptowane połączenie. Nie wystawiaj serwera poza sieć labową.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Network Communication](../06-network-communication/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-06-ls1/solution.py)
