# PY-06-LS2 — Client Socket

**Przewidywany czas:** 10-15 min.

## Zadanie i instrukcja wykonania

1. Uruchom Kali w Live mode, otwórz terminal i wykonaj `ip a`. Przykładowy IPv4 na eth0: 10.0.0.5/24.
2. Uruchom Netcat jako listener: `nc -lvnp 4444` (opcja zależna od implementacji).
3. Utwórz klienta Python i połącz się z adresem Kali oraz portem listenera, pozostaw połączenie przez 5 sekund i zamknij. Potwierdź komunikat w Netcat.

## Rozwiązanie

```python
import socket
import time
with socket.socket() as sock:
    sock.connect(('10.0.0.5', 4444))
    time.sleep(5)
```

## Wyniki, wyjaśnienia i uwagi

Instrukcja laboratoryjna kończy się po ip a; dalsza procedura to rekonstrukcja na podstawie notatek i rozdziału socketów. Adres dopasuj do swojej VM.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Network Communication](../06-network-communication/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-06-ls2/solution.py)
