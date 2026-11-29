# Przykłady funkcji: przekazywanie argumentów, kostki i obiekty


## Argumenty pozycyjne i domyślne

```python
def jakas_funkcja(argument1, argument2='123'):
    print(argument1)
    print(argument2)
argument1 = 'hello'
argument2 = 123
jakas_funkcja(argument2, argument1)  # 123, hello
jakas_funkcja(argument2)             # 123, 123 (drugie str)

def calculation(x, y):
    answer = x + y
    return answer
print(calculation(2, 4))             # 6

def return_multiple():
    first_name = 'John'
    last_name = 'Doe'
    return first_name, last_name
print(return_multiple())             # ('John', 'Doe')
```

Nazwy argumentów u wywołującego nie determinują kolejności przypisania. Przekazywanie wartości pozycyjnie wiąże pierwszy argument z pierwszym parametrem. Jawne `argument2=...` pozwala wiązać po nazwie. `return` pozwala przypisać wynik do zmiennej lub rozpakować krotkę.

## Symulacja wielu rzutów kostką i zliczanie wyników

```python
from random import randrange

def main():
    dice = {1:0, 2:0, 3:0, 4:0, 5:0, 6:0}
    dice_roll_res(dice)

def dice_rolling():
    rolls = int(input('Times to roll the dice: '))
    print('Rolling the dice')
    return rolls

def dice_roll_res(dice):
    for i in range(dice_rolling()):
        roll_res = randrange(1, 7)
        dice[roll_res] += 1
    print(dice)
main()
```

Wartości w słowniku zliczają wystąpienia 1–6, a suma wartości odpowiada liczbie rzutów (dla nieujemnej liczby). Słownik jest przekazany jako obiekt i modyfikowany przez funkcję. `randrange(1,7)` wyklucza 7.

## Przykład global

```python
name = 'John'
def hello():
    global name
    print('hello, {}'.format(name))
    name = 'Doe'
hello()
print(name)
```

Wynikiem jest hello, John i następnie Doe. Sam odczyt nie wymaga `global`; deklaracja jest tu potrzebna do ponownego przypisania nazwy globalnej.

## Obiekty z polami domyślnymi

```python
class Samochod:
    def __init__(self):
        self.color = None
        self.window_number = None
        self.price = None
        self.moc_silnika = None
        self.wysokosc = 0
        self.liczba_pasazerow = 0
samochod1 = Samochod()
samochod2 = Samochod()
samochod3 = Samochod()
samochod1.color = 'Red'
samochod1.price = 123213
samochod1.window_number = 3
samochod3.liczba_pasazerow = 3
print(samochod1.__dict__)
```

Można później uzupełnić pola. Przypisanie `samochod2 = ('Blue', 1232, 6)` zastąpiłoby referencję do obiektu krotką, a nie uzupełniło atrybuty. Wymagane wartości lepiej inicjalizować w `__init__`.


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-05-LS1 — Calculator](../labs/py-05-ls1.md)
- [PY-05-LS2 — Returning Lists](../labs/py-05-ls2.md)
- [PY-05-LS3 — Scope Behavior](../labs/py-05-ls3.md)
- [PY-05-LS4 — Main Identification](../labs/py-05-ls4.md)
- [PY-05-LS5 — Bullseye](../labs/py-05-ls5.md)
- [PY-05-LS6 — Recursive Search](../labs/py-05-ls6.md)
- [PY-05-LS7 — Directory Listing](../labs/py-05-ls7.md)
- [PY-05-LS8 — Car Creation](../labs/py-05-ls8.md)
