# PY-04-LS4 — Extracting Lines

**Przewidywany czas:** 10—20 min.

## Zadanie i instrukcja wykonania

1. Pobierz ścieżkę katalogu i nazwę pliku jako osobne wartości `path` oraz `filename`.
2. Otwórz plik z prawem odczytu. Połącz elementy ścieżki.
3. Iteruj po obiekcie pliku i wypisuj każdy wiersz.
4. Zamknij plik po pętli.

## Rozwiązanie

```python
import os
path = input('Enter file path: ')
filename = input('Enter filename: ')
file = open(os.path.join(path, filename), 'r', encoding='utf-8')
for line in file:
    print(line, end='')
file.close()
```

## Wyniki, wyjaśnienia i uwagi

Użyto `os.path.join` zamiast ręcznego doklejania separatora, aby przykład działał także na macOS i Linux.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls4/solution.py)
