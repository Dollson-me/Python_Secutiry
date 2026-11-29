# PY-02-LS3 — Advanced Conditions

**Przewidywany czas:** 10—20 min.

## Zadanie i instrukcja wykonania

1. Pobierz ocenę liczbową `grade`; zastosuj int.
2. Ustaw progi w kolejności malejącej: >=90 A, >=80 B, >=70 C, >=65 D, >=0 F.
3. Dla liczby ujemnej wyświetl komunikat błędu. Sprawdź wszystkie granice.

## Rozwiązanie

```python
grade = int(input("Enter your grade: "))
if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 65:
    print("D")
elif grade >= 0:
    print("F")
else:
    print("ERROR: Grades cannot be negative numbers or words.")
```

## Wyniki, wyjaśnienia i uwagi

Kod ćwiczeniowy nie łapie słów: int() zgłosi ValueError, a wartość >100 da A. Uzupełnienie: waliduj 0–100 i obsługuj ValueError przed sprawdzaniem progów.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Data Types & Conditions](../02-data-types-conditions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-02-ls3/solution.py)
