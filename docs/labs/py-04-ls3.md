# PY-04-LS3 — Handling Files

**Przewidywany czas:** 10-20 min.

## Zadanie i instrukcja wykonania

### Task 1 — Write Error

Utwórz `file.txt` z dowolnym tekstem. Otwórz go w trybie `r` za pomocą `with`, spróbuj wykonać `write()` i odczytaj wyjątek. Dodaj try/except i komunikat, że nie można zapisać do pliku otwartego tylko do odczytu.

### Task 2 — Handling Files

1. Utwórz nowy skrypt. Otwórz nieistniejący `file.txt` w trybie append (powstanie automatycznie).
2. Pobieraj tekst w pętli nieskończonej. Jeżeli `message.lower() == 'exit'`, zakończ bez zapisywania słowa exit.
3. W przeciwnym razie zapisz wiadomość i znak nowej linii. Po pętli zamknij plik.
4. Zabezpiecz kod try/except przed błędami zapisu. Uruchom przez Run, wpisz kilka wierszy i exit, otwórz plik w drzewku projektu i porównaj zawartość.

## Rozwiązanie

```python
from io import UnsupportedOperation
try:
    with open('file.txt', 'r', encoding='utf-8') as text:
        text.write('Test')
except UnsupportedOperation:
    print('Cannot write to a file in read mode')

try:
    file = open('file.txt', 'a', encoding='utf-8')
    try:
        while True:
            message = input('Enter text or exit: ')
            if message.lower() == 'exit':
                break
            file.write(message + '\n')
    finally:
        file.close()
except OSError as error:
    print(error)
```

## Wyniki, wyjaśnienia i uwagi

Jeśli pierwszy plik nie istnieje, otrzymasz FileNotFoundError. Przykład używa finally, aby plik został zamknięty również w razie błędu.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls3/solution.py)
