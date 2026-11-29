# PY-02-LS6 — Data Structure

**Przewidywany czas:** 10-15 min.

## Zadanie i instrukcja wykonania

1. Skopiuj zagnieżdżoną strukturę.
2. Wypisz 5000, słownik stanów i miast, listę ubrań, Phoenix, jeans.
3. Usuń 7000 przez `del`, wypisz strukturę. Dodaj `new value` przez append i wypisz ponownie.

## Rozwiązanie

```python
structure = [{'Arizona': 'Phoenix', 'California': 'Sacramento', 'Hawaii': 'Honolulu'}, 5000, 6000, 7000, ['hat', 't-shirt', 'jeans']]
print(structure[1])
print(structure[0])
print(structure[4])
print(structure[0]['Arizona'])
print(structure[4][2])
del structure[3]
print(structure)
structure.append('new value')
print(structure)
```

## Wyniki, wyjaśnienia i uwagi

Po usunięciu 7000 lista ubrań przesuwa się na indeks 3.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Data Types & Conditions](../02-data-types-conditions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-02-ls6/solution.py)
