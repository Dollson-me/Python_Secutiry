# PY-04-LS7 — Encoding & Decoding the Secret

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Zaimportuj base64. Pobierz sekret w formie tekstu.
2. Zmień `str` na `bytes` przez encode(), wykonaj b64encode, opcjonalnie zmień rezultat na str.
3. Zdekoduj przez b64decode. Wypisz zakodowany oraz zdekodowany sekret.

## Rozwiązanie

```python
import base64
secret = input('Enter your secret: ')
encoded = base64.b64encode(secret.encode()).decode()
decoded = base64.b64decode(encoded)
print('Encoded:', encoded)
print('Decoded:', decoded)
```

## Wyniki, wyjaśnienia i uwagi

`Hello` → `SGVsbG8=` → `b'Hello'`. Aby otrzymać tekst, `decoded.decode()`. Base64 to kodowanie, nie szyfrowanie.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls7/solution.py)
