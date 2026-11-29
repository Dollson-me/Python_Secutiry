# PY-03-LS2 — Loops in Nested Lists

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

1. Utwórz pustą listę `classroom`.
2. Zewnętrzna pętla `range(7)` dodaje po jednej pustej liście, reprezentującej salę.
3. Wewnątrz pętla `range(1, 11)` dodaje numery uczniów do `classroom[i]`.
4. Po zakończeniu obu pętli wypisz wynik.

## Rozwiązanie

```python
classroom = []
for i in range(7):
    classroom.append([])
    for students in range(1, 11):
        classroom[i].append(students)
print(classroom)
```

## Wyniki, wyjaśnienia i uwagi

7 odrębnych list, każda ma 10 liczb od 1 do 10.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Loops](../03-loops/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-03-ls2/solution.py)
