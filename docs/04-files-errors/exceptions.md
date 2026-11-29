# Obsługa wyjątków i błędów


Błąd składni wykrywa parser, wyjątek (exception) to zdarzenie przerywające normalny przepływ wykonywania. Nieobsłużony wyjątek zwykle kończy skrypt i tworzy traceback. Przykład: `10/0` zgłasza ZeroDivisionError, więc kolejna instrukcja nie zostanie wykonana. Blok `try` obejmuje ryzykowne operacje. Po wyjątku pozostała część try jest pomijana, interpreter szuka pasującego `except`. Po obsłudze program może kontynuować, zgłosić problem, ponowić próbę lub wywołać funkcję naprawczą. `except Exception as error` wiąże obiekt wyjątku; wypisz `str(error)`, loguj kontekst i nie ujawniaj sekretów.

```python
try:
    num1 = 10
    num2 = 0
    div = num1 / num2
    print(div)
except ZeroDivisionError as error:
    print('Cannot divide by zero:', error)
except Exception as error:
    print('Other error:', error)
else:
    print('No error occurred')
finally:
    print('This runs anyway')
print(15 + 20)  # 35
```

`else` wykonuje się, gdy try zakończy się bez wyjątku. `finally` wykonuje się przy normalnym i wyjątkowym wyjściu, służy do zwalniania zasobów. `raise` zgłasza wyjątek (nie tylko drukuje tekst), samo `raise` ponownie zgłasza bieżący wyjątek. `assert` sprawdza założenie podczas debugowania; nie zastępuje walidacji danych produkcyjnych.

```python
def check_age(age):
    if age < 18:
        raise ValueError('The user is younger than 18')
    return age
try:
    check_age(17)
except ValueError as error:
    print(error)
```

| Wyjątek | Znaczenie |
|---|---|
| BaseException | Korzeń hierarchii wyjątków |
| Exception | Bazowy typ zwykłych błędów aplikacji |
| StopIteration | Iterator nie ma kolejnego elementu |
| SystemExit | Zgłaszany przez sys.exit() |
| StandardError | Historyczny typ z Python 2; brak w Python 3 |
| ArithmeticError | Bazowy typ błędów arytmetycznych |
| ZeroDivisionError | Dzielenie lub modulo przez zero |
| OverflowError | Wynik poza zakresem reprezentacji danej operacji |
| FloatingPointError | Błąd operacji zmiennoprzecinkowej (rzadki w CPython) |
| AssertionError | Nieudane assert |
| EOFError | Koniec wejścia, np. przy input() |
| ImportError | Nie można zaimportować modułu/nazwy |
| ModuleNotFoundError | Nie znaleziono modułu |
| NameError | Nieznana nazwa zmiennej |
| KeyError | Brak klucza słownika |
| IndexError | Indeks poza sekwencją |
| TypeError | Operacja na nieodpowiednim typie |
| ValueError | Typ odpowiedni, ale nieprawidłowa wartość |
| KeyboardInterrupt | Przerwanie przez użytkownika (np. Ctrl+C) |
| OSError | Błąd OS, pliku, gniazda itp. |
| FileNotFoundError | Brak wskazanego pliku/katalogu |
| PermissionError | Brak uprawnień |
| FileExistsError | Plik/katalog już istnieje |
| ConnectionRefusedError | Odrzucone połączenie |
| TimeoutError | Przekroczony czas operacji |

Kolejność except ma znaczenie: specyficzne przed ogólnymi. `KeyboardInterrupt` i `SystemExit` nie dziedziczą po Exception. Nie stosuj gołego except, chyba że świadomie obsługujesz również przerwania. Błędy poza try nie zostaną przez jego except przechwycone. Dokumentacja: [Built-in Exceptions](https://docs.python.org/3/library/exceptions.html).


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-04-LS1 — Try & Except Practice](../labs/py-04-ls1.md)
- [PY-04-LS2 — Error Handling](../labs/py-04-ls2.md)
- [PY-04-LS3 — Handling Files](../labs/py-04-ls3.md)
- [PY-04-LS4 — Extracting Lines](../labs/py-04-ls4.md)
- [PY-04-LS5 — OS Module & Open Function](../labs/py-04-ls5.md)
- [PY-04-LS6 — OS Module](../labs/py-04-ls6.md)
- [PY-04-LS7 — Encoding & Decoding the Secret](../labs/py-04-ls7.md)
- [PY-04-LS8 — Copying Files](../labs/py-04-ls8.md)
- [PY-04-LS9 — Open Questions](../labs/py-04-ls9.md)
