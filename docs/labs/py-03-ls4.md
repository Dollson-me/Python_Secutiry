# PY-03-LS4 — User Dictionary

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Utwórz `servicePorts = {}` i pętlę while.
2. Poproś o nazwę usługi, przerwij dla tekstu `0`.
3. Pobierz numer portu, przerwij dla `0`.
4. Dodaj parę klucz–wartość. Powtarzaj aż użytkownik zakończy. Wypisz słownik po pętli.
5. Przetestuj DNS, 53, 0.

## Rozwiązanie

```python
servicePorts = {}
service = port = ""
while service != "0" and port != "0":
    service = input("Please enter a service's name or type '0' to stop: ")
    if service == "0":
        break
    port = input("Please enter a port number or type '0' to stop: ")
    if port == "0":
        break
    servicePorts[service] = port
print(servicePorts)
```

## Wyniki, wyjaśnienia i uwagi

Wynik: `{'DNS': '53'}`. Port pozostaje tekstem, ponieważ nie wykonano int().

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Loops](../03-loops/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-03-ls4/solution.py)
