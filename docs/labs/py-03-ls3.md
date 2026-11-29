# PY-03-LS3 — Loops and Conditions

**Przewidywany czas:** 20 — 30 min.

## Zadanie i instrukcja wykonania

1. Utwórz licznik 0. Pętla while działa, gdy licznik <10.
2. W każdej iteracji dodaj 1. Gdy licznik ==6, wypisz Found! i przerwij pętlę.
3. Uruchom plik prawym przyciskiem → Run. Następnie dodaj else do if, wypisując Check i aktualną wartość.

## Rozwiązanie

```python
counter = 0
while counter < 10:
    counter += 1
    if counter == 6:
        print("Found!")
        break
    else:
        print("Check {}".format(counter))
```

## Wyniki, wyjaśnienia i uwagi

Check 1–5, następnie Found!, bez wartości 7–10.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Loops](../03-loops/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-03-ls3/solution.py)
