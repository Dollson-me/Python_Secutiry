# PY-05-LS6 — Recursive Search

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

1. Zapisz listę z liczbami, tekstami i zagnieżdżonymi listami.
2. Zdefiniuj `print_numbers(item_list)` i iteruj po przekazanym obiekcie.
3. Jeżeli typ to int, wypisz wartość; jeżeli list, wywołaj funkcję rekurencyjnie z tą listą. Inne typy pomiń.
4. Wywołaj funkcję na całej liście.

## Rozwiązanie

```python
lst = [1, 2, 'a', [4, 5, 'b', 6], [7, [8, 'd', 9]]]
def print_numbers(item_list):
    for item in item_list:
        if type(item) == int:
            print(item)
        elif type(item) == list:
            print_numbers(item)
print_numbers(lst)
```

## Wyniki, wyjaśnienia i uwagi

Wynik: 1, 2, 4, 5, 6, 7, 8, 9. Rekurencja schodzi w strukturę w głąb.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls6/solution.py)
