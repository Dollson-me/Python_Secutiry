# PY-02-LS5 — IP Address to Binary Converter

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Pobierz IPv4; podziel `.split(".")`; wypisz listę oktetów.
2. Przypisz każdy z czterech elementów (indeksy 0–3) do `First`, `Second`, `Third`, `Fourth` jako int.
3. Użyj `bin()` i odetnij prefiks `0b` przez `[2:]`. Wyświetl każdą parę dziesiętna:binarna.

## Rozwiązanie

```python
ip_address = input("Enter an IP address: ")
ip_octets = ip_address.split(".")
print(ip_octets)
First = int(ip_octets[0])
Second = int(ip_octets[1])
Third = int(ip_octets[2])
Fourth = int(ip_octets[3])
print("{}: {}".format(First, bin(First)[2:]))
print("{}: {}".format(Second, bin(Second)[2:]))
print("{}: {}".format(Third, bin(Third)[2:]))
print("{}: {}".format(Fourth, bin(Fourth)[2:]))
```

## Wyniki, wyjaśnienia i uwagi

192: 11000000. `bin(10)` → `0b1010`. Uzupełnienie: `format(n, "08b")` do pełnych ośmiu bitów; waliduj 4 oktety 0–255.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Data Types & Conditions](../02-data-types-conditions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-02-ls5/solution.py)
