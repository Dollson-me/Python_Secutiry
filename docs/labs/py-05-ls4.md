# PY-05-LS4 — Main Identification

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

1. Utwórz `message.py` z funkcją main wypisującą nazwę modułu.
2. Utwórz drugi plik, np. `launcher.py`, zaimportuj message i zdefiniuj własną funkcję main wywołującą `message.main()`.
3. Poza funkcją sprawdź `__name__ == '__main__'`, wypisz nazwę i wywołaj main. Uruchom drugi plik.

## Rozwiązanie

```python
# message.py
def main():
    print('Hello from:', __name__)
```

## Wyniki, wyjaśnienia i uwagi

Drugi plik — `launcher.py`:

```python
import message
def main():
    message.main()
if __name__ == '__main__':
    print(__name__)
    main()
```

Wynik: `__main__`, potem `Hello from: message`. Import nie zmienia `__name__` modułu na `__main__`.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`message.py`](../examples/py-05-ls4/message.py)
- [`launcher.py`](../examples/py-05-ls4/launcher.py)
