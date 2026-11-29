# PY-02-LS2 — Basic Conditions

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Pobierz imię i wiek.
2. Zmień typ wieku na int.
3. Wyświetl powitanie z `.format()`.
4. Zbuduj if/else z granicą 21 lat (stała przyjęta w zadaniu).

## Rozwiązanie

```python
name = input("What is your name? ")
age = input("What is your age? ")
age = int(age)
print("Hello {}, your age is {}".format(name, age))
if age >= 21:
    print("You can buy an alcoholic beverage")
else:
    print("You cannot buy an alcoholic beverage")
```

## Wyniki, wyjaśnienia i uwagi

Wiek 20 → odmowa, 21 → zgoda. To przykład programistyczny, nie uniwersalny przepis prawa.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Data Types & Conditions](../02-data-types-conditions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-02-ls2/solution.py)
