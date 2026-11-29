# PY-05-LS8 — Car Creation

**Przewidywany czas:** 20-30 min.

## Zadanie i instrukcja wykonania

1. Utwórz klasę Car z metodą __init__(self,color,windows_number,price).
2. Przypisz każdy parametr do odpowiedniego atrybutu self.
3. Utwórz dwa obiekty (Red, 4, 100000 oraz Blue, 2, 300500).
4. Wypisz kolor pierwszego i cenę drugiego.

## Rozwiązanie

```python
class Car:
    def __init__(self, color, windows_number, price):
        self.color = color
        self.windows_number = windows_number
        self.price = price
car1 = Car('Red', 4, 100000)
car2 = Car('Blue', 2, 300500)
print(car1.color)
print(car2.price)
```

## Wyniki, wyjaśnienia i uwagi

Wynik: Red, 300500. Instancje mają odrębne atrybuty.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls8/solution.py)
