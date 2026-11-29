# PY-03-LS1 — Range Loop

**Przewidywany czas:** 10 — 20 min.

## Zadanie i instrukcja wykonania

1. Utwórz projekt i plik Python. Pobierz górną granicę `upper_bound`.
2. Przekonwertuj wartość na int. Zbuduj `for x in range(1, upper_bound)`.
3. Wypisz wartość iteracji z formatowaniem.

## Rozwiązanie

```python
upper_bound = input("Enter upper bound: ")
upper_bound = int(upper_bound)
for x in range(1, upper_bound):
    print("Iteration: {}".format(x))
```

## Wyniki, wyjaśnienia i uwagi

Dla 5 wypisane są 1, 2, 3, 4; granica stop jest wyłączna.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Loops](../03-loops/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-03-ls1/solution.py)
