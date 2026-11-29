# PY-04-LS6 — OS Module

**Przewidywany czas:** 30—40 min.

## Zadanie i instrukcja wykonania

1. Zaimportuj os oraz datetime; utwórz pętlę.
2. Wypisz katalog roboczy (`getcwd`), pobierz nazwę nowego katalogu, utwórz go (`mkdir`), przejdź do niego (`chdir`) i ponownie wypisz `getcwd`.
3. Sprawdź, czy katalog istnieje. Pobierz nazwę pliku, otwórz go z możliwością odczytu i zapisu.
4. Zapisz komunikat o utworzeniu i aktualny czas z `datetime.datetime.now()`.
5. Wypisz `os.listdir()`, przerwij pętlę. Obsłuż wyjątki związane z plikami.

## Rozwiązanie

```python
import os
import datetime
while True:
    try:
        print('Current directory: ' + os.getcwd())
        new_dir_name = input('Enter directory name: ')
        os.mkdir(new_dir_name)
        os.chdir(new_dir_name)
        print('Current directory: ' + os.getcwd())
        if os.path.isdir(os.getcwd()):
            file_name = input('Enter file name: ')
            with open('{}.txt'.format(file_name), 'w+', encoding='utf-8') as new_file:
                new_file.write('File created at ' + str(datetime.datetime.now()))
            print('File created successfully')
            print(os.listdir())
            break
    except OSError as error:
        print(error)
        break
```

## Wyniki, wyjaśnienia i uwagi

W ćwiczeniu sprawdzenie katalogu po chdir wymaga ścieżki aktualnego katalogu (lub zapisanej ścieżki absolutnej), a nie ponownie samej nazwy względnej.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls6/solution.py)
