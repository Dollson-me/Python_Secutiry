# Zmienne, typy, input, print i casting


Zmienna to nazwa związana z obiektem; pozwala zachować wartość do dalszego użycia. Python typuje obiekty dynamicznie, nie wymaga wcześniejszej deklaracji typu nazwy. Typowanie dynamiczne nie oznacza braku kontroli typów. Literał to bezpośrednio zapisana wartość w kodzie.

| Typ | Znaczenie | Przykład |
|---|---|---|
| str | Unicode, tekst | `"10"`, `"dog"`, `"d"` |
| int | Liczba całkowita, ograniczona pamięcią | `42`, `-5` |
| float | Zmiennoprzecinkowa | `42.0`, `1.75` |
| bool | Wartość logiczna | `True`, `False` |
| bytes | Sekwencja bajtów | `b'hello'` |
| NoneType | Brak wartości | `None` |

Python nie ma osobnego typu char; pojedynczy znak to str o długości 1. `42.0` nadal jest float. `input(prompt)` wyświetla opcjonalny prompt, pobiera wiersz i zwraca tekst nawet dla liczby. `print` konwertuje argumenty do reprezentacji tekstowej, przyjmuje wiele wartości, `sep` i `end`. Znak `\n` oznacza nowy wiersz. Jeśli okno uruchomione dwuklikiem natychmiast znika, końcowe `input('Press Enter to quit')` może zatrzymać program; lepiej uruchamiać skrypt z terminala.

```python
name = input('Please enter your name: ')
age = input('Please enter your age: ')
height = input('Please enter your height: ')
print(name, age, height)
print(type(age))
age = int(age)
height = float(height)
print(type(age), type(height))
print('The name is %s and the age is %s' % (name, age))
print('The name is {} and the age is {}'.format(name, age))
print(f'The name is {name} and the age is {age}')
```

`int()` konwertuje liczbę lub odpowiedni tekst do int; dla float obcina część ułamkową w kierunku zera (`int(-2.1) == -2`). `float()` tworzy float, `str()` tworzy reprezentację tekstową, `type()` zwraca typ. `int('abc')` → ValueError. `int('2.1')` też nie działa. `"2"+"3"` → `'23'`, `2+3` → 5, `"2"+3` → TypeError. `%s` oznacza tekst, `%d` liczbę całkowitą; `.format()` podstawia pola `{}`; f-string pozwala użyć wyrażeń i specyfikatorów, np. `f'{height:.2f}'`. 


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-02-LS1 — Working with User Input](../labs/py-02-ls1.md)
- [PY-02-LS2 — Basic Conditions](../labs/py-02-ls2.md)
- [PY-02-LS3 — Advanced Conditions](../labs/py-02-ls3.md)
- [PY-02-LS4 — Dictionary Lab](../labs/py-02-ls4.md)
- [PY-02-LS5 — IP Address to Binary Converter](../labs/py-02-ls5.md)
- [PY-02-LS6 — Data Structure](../labs/py-02-ls6.md)
