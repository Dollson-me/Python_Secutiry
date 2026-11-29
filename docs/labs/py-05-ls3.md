# PY-05-LS3 — Scope Behavior

**Przewidywany czas:** 10—20 min.

## Zadanie i instrukcja wykonania

1. Zadeklaruj dwie zmienne globalne o wartościach 5 i 20.
2. W funkcji `local_change()` przypisz `global_var=10` i wypisz.
3. Zadeklaruj `global changed_global_var`, zwiększ o 5, wypisz.
4. Wywołaj funkcję, następnie wypisz obie wartości na zewnątrz.

## Rozwiązanie

```python
global_var = 5
changed_global_var = 20
def local_change():
    global_var = 10
    print("inside function global_var's value: ", global_var)
    global changed_global_var
    changed_global_var += 5
    print("inside function changed_global_var's value: ", changed_global_var)
local_change()
print("outside function global_var's value: ", global_var)
print("outside function changed_global_var's value: ", changed_global_var)
```

## Wyniki, wyjaśnienia i uwagi

Wewnątrz 10 i 25; na zewnątrz 5 i 25. Przypisanie bez global tworzy lokalną nazwę.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls3/solution.py)
