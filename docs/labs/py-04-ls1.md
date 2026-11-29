# PY-04-LS1 — Try & Except Practice

**Przewidywany czas:** 10-20 min.

## Zadanie i instrukcja wykonania

1. Utwórz projekt i plik Python. Pobierz liczbę do `num1`, ustaw `num2=0`.
2. W bloku try wykonaj dzielenie i print. Przechwyć ZeroDivisionError.
3. Dodaj obsługę TypeError, przetestuj słowo zamiast liczby; zidentyfikuj, dlaczego operacja dzielenia nie zachodzi.

## Rozwiązanie

```python
try:
    num1 = int(input("Enter a number: "))
    num2 = 0
    div = num1 / num2
    print(div)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except TypeError:
    print("Invalid type!")
except ValueError:
    print("Invalid number!")
```

## Wyniki, wyjaśnienia i uwagi

Uzupełnienie korekcyjne: `int("abc")` zgłasza ValueError, nie TypeError. Ostatni except dodano świadomie.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls1/solution.py)
