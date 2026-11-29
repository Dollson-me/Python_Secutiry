# PY-05-LS2 — Returning Lists

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

Utwórz kilka funkcji zwracających różne struktury danych i sprawdź typ każdego rezultatu. Rozróżnij listę, krotkę i słownik. Wypisz wartości oraz type().

## Rozwiązanie

```python
def return_list():
    return [1, 2, 3]
def return_tuple():
    return 1, 2, 3
def return_dict():
    return {'a': 1, 'b': 2}
for result in (return_list(), return_tuple(), return_dict()):
    print(result, type(result))
```

## Wyniki, wyjaśnienia i uwagi

W dostępnej instrukcji znajdują się cel, wymagania i środowisko, bez szczegółowych danych zadania. To przykładowe rozwiązanie autorskie, nie odtworzenie niezałączonej strony.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls2/solution.py)
