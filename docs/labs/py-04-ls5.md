# PY-04-LS5 — OS Module & Open Function

**Przewidywany czas:** 20—40 min.

## Zadanie i instrukcja wykonania

1. Utwórz plik Python, pobierz nazwę pliku wynikowego, zaimportuj os.
2. Uruchom `ping 8.8.8.8` w Windows; na macOS/Linux użyj `ping -c 4 8.8.8.8`.
3. Zapisz stdout do pliku z przekierowaniem `>>` (append).
4. Otwórz plik w trybie r i sprawdź obecność `ms`. Wypisz informację o dostępności sieci lub jej braku.
5. Otwórz plik i porównaj wynik polecenia z komunikatem.

## Rozwiązanie

```python
import os
import subprocess
file_name = input('Enter a filename: ')
args = ['ping', '-n' if os.name == 'nt' else '-c', '4', '8.8.8.8']
with open(file_name + '.txt', 'a', encoding='utf-8') as file:
    result = subprocess.run(args, stdout=file, stderr=subprocess.STDOUT)
with open(file_name + '.txt', 'r', encoding='utf-8') as file:
    if 'ms' in file.read():
        print('You have an internet connection')
    else:
        print("You don't have an internet connection")
print('Exit code:', result.returncode)
```

## Wyniki, wyjaśnienia i uwagi

Oryginalny mechanizm używa `os.system` i przekierowania `>>`; przykład wykorzystuje subprocess, żeby nazwa pliku nie była interpretowana przez shell. `ms` nie jest wiarygodnym testem Internetu: może wystąpić w statystykach nawet bez odpowiedzi; kod zakończenia i test DNS/HTTPS są lepszym uzupełnieniem.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls5/solution.py)
