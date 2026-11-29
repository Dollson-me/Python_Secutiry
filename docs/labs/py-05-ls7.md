# PY-05-LS7 — Directory Listing

**Przewidywany czas:** 30—40 min.

## Zadanie i instrukcja wykonania

1. Importuj os i sys, przygotuj separator tekstowy `line`.
2. Zapisz i wypisz `sys.platform`. Pobierz `root_folder`.
3. Zdefiniuj `mapper(path)`, przeiteruj `os.listdir(path)`, utwórz pełną ścieżkę.
4. Dla pliku wypisz ścieżkę i rozmiar `os.stat(full_path).st_size`; dla katalogu wypisz nagłówek i wywołaj mapper rekurencyjnie. Dla innego typu wypisz komunikat.
5. Otocz mapowanie try/except Exception as error i wypisz błąd. Wywołaj mapper(root_folder).

## Rozwiązanie

```python
import os
import sys
line = '-' * 30
system = sys.platform
print('System: {}'.format(system))
root_folder = input('Enter directory path: ')
def mapper(path):
    try:
        for item in os.listdir(path):
            full_path = os.path.join(path, item)
            if os.path.islink(full_path):
                print('Symlink:', full_path)
            elif os.path.isfile(full_path):
                size = os.stat(full_path).st_size
                print('{}: {} bytes'.format(full_path, size))
            elif os.path.isdir(full_path):
                print('{} {} {}'.format(line, item, line))
                mapper(full_path)
            else:
                print('Unknown object:', full_path)
    except OSError as error:
        print(error)
mapper(root_folder)
```

## Wyniki, wyjaśnienia i uwagi

Uzupełnienie: pomijamy dowiązania symboliczne, żeby uniknąć cykli. Użyj własnego katalogu, nie całego dysku.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls7/solution.py)
