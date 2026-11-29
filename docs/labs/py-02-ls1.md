# PY-02-LS1 — Working with User Input

**Przewidywany czas:** 10-15 min.

## Zadanie i instrukcja wykonania

1. Pobierz dwie wartości przez input i przypisz do `x_string`, `y_string`.
2. Dodaj je przed konwersją: dlaczego wynik jest połączeniem tekstów? `input()` zwraca `str`.
3. Przekonwertuj obie wartości na int.
4. Wypisz sumę, różnicę, iloczyn, iloraz i resztę z dzielenia.

## Rozwiązanie

```python
x_string = input("Enter 1st number:")
y_string = input("Enter 2nd number:")
print("Sum:", x_string + y_string)
x = int(x_string)
y = int(y_string)
print("Sum:", x+y)
print("Difference:", x-y)
print("Multiplication:", x*y)
print("Division:", x/y)
print("Remainder:", x%y)
```

## Wyniki, wyjaśnienia i uwagi

Dla 8 i 3: 83, 11, 5, 24, 2.6666666666666665, 2. Druga liczba nie może być zerem przy dzieleniu i modulo.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Data Types & Conditions](../02-data-types-conditions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-02-ls1/solution.py)
