# Funkcje, parametry, argumenty i return


Funkcja to nazwany, wielokrotnie używany blok kodu wykonywany po wywołaniu. Metoda jest funkcją związaną z obiektem/klasą, procedura zwykle nie zwraca użytecznego wyniku. `def nazwa(parametry):` deklaruje obiekt funkcji; nazwy zwykle snake_case i małe litery. Parametr to nazwa w definicji, argument to wartość w wywołaniu. Argumenty mogą mieć dowolny typ, także listy, słowniki, bool i funkcje. Argumenty pozycyjne wiążą się według kolejności; nazwane według nazwy parametru. Ciało funkcji ma własny zakres. Funkcja musi istnieć w czasie wywołania; można definiować funkcje wewnątrz innych funkcji.

```python
from datetime import datetime

def greetings():
    name = input('Enter your name: ')
    print('Welcome, {}!'.format(name))
    return name

def get_time():
    print('Current time:', datetime.now().strftime('%H:%M:%S'))

def get_user_name_and_email():
    return input('Enter your mail please: ')

def print_details():
    name = greetings()
    mail = get_user_name_and_email()
    print('User details\nname : {}\nmail : {}'.format(name, mail))

get_time()
print_details()
```

`return` kończy bieżącą funkcję i przekazuje wartość wywołującemu. `print` nie jest return; samo wypisanie nic nie zwraca do obliczeń. Brak return, `return` bez wartości i `return None` zwracają None. Wynik może być przypisany, porównany, wydrukowany lub przekazany dalej.

```python
def print_sum(num1, num2):
    result = num1 + num2
    print('The sum of {} + {} = {}'.format(num1, num2, result))
    return result
print(print_sum(8, 9))  # 17
```

## Wartości domyślne, kilka rezultatów i None

```python
def print_my_mood(mood='happy'):
    print(mood)
print_my_mood()
print_my_mood('sad')

def return_multiple():
    name = 'dani'
    last = 'israeli'
    return name, last

def return_list(color1, color2):
    return [color1, color2]

def return_dictionary():
    dictionary = {}
    dictionary['Color'] = 'Blue'
    dictionary['Name'] = 'dani'
    return dictionary
print(return_multiple())
print(return_list('red', 'blue'), type(return_list('red', 'blue')))
print(return_dictionary(), type(return_dictionary()))
```

Wiele wartości rozdzielonych przecinkiem tworzy krotkę, którą można rozpakować. Wartość domyślna jest używana, jeśli argument pominięto; przekazanie argumentu ją zastępuje. None jest pojedynczym obiektem typu NoneType, nie jest 0, False ani pustym stringiem (choć `bool(None)` jest False). Sprawdzaj `result is None`. Nie używaj mutowalnej listy jako domyślnego argumentu bez świadomego współdzielenia.

Przykład matematyczny z `math.pi`, potęgą i zaokrąglaniem do dwóch miejsc:

```python
import math
def calculate_sphere_volume(radius):
    return (4 / 3) * math.pi * radius ** 3
def round_to_second_decimal_place(number):
    return round(number, 2)
radius = int(input('Please enter radius in [m]: '))
result = calculate_sphere_volume(radius)
print('The volume of the sphere is:', round_to_second_decimal_place(result), 'm3')
```

Dla r=5 otrzymamy 523.6 m³ (format `.2f` da 523.60). 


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
