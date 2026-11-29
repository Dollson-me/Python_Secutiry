# PY-04-LS8 — Copying Files

**Przewidywany czas:** 10 — 20 min.

## Zadanie i instrukcja wykonania

1. Zaimportuj os. Utwórz nowy katalog, w nim plik tekstowy.
2. Poproś o ścieżkę, oryginalną nazwę i nową nazwę pliku.
3. Skopiuj plik poleceniem właściwym dla OS (`copy` Windows, `cp` UNIX) przez os.system. Sprawdź uprawnienia i powstanie kopii.
4. Otocz tworzenie katalogu blokiem try/except i wypisz komunikat, jeśli już istnieje.

## Rozwiązanie

```python
import os
import shutil
try:
    os.mkdir('test_dir')
except FileExistsError:
    print('Directory already exists')
with open(os.path.join('test_dir', 'test.txt'), 'a', encoding='utf-8') as file:
    file.write('Sample text\n')
path = input('Enter path: ')
file_name = input('Enter filename: ')
new_name = input('Enter new filename: ')
shutil.copyfile(os.path.join(path, file_name), os.path.join(path, new_name))
```

## Wyniki, wyjaśnienia i uwagi

Uzupełnienie techniczne: shutil.copyfile daje tę samą funkcjonalność bez wstrzykiwania poleceń powłoki z input(). Kopia może nadpisać istniejący plik; używaj katalogu testowego.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls8/solution.py)
