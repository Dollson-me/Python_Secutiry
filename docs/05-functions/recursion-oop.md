# Rekurencja, call stack i programowanie obiektowe


## Rekurencja

Rekurencja występuje, gdy funkcja wywołuje samą siebie bezpośrednio lub pośrednio. Ma warunek bazowy zatrzymujący dalsze wywołania oraz krok rekurencyjny zmniejszający problem. Każde wywołanie tworzy ramkę na stosie (call stack), a powrót usuwa ramkę. Duża głębokość może powodować RecursionError i zwiększać użycie pamięci. Algorytm rekurencyjny często da się zapisać iteracyjnie, np. stos jawny lub while.

```python
def print_when_result_is_zero(res):
    if res > 0:
        res -= 1
        print('result is', res)
        print_when_result_is_zero(res)
    else:
        print('done, result is zero')
print_when_result_is_zero(5)
```

Przejście po zagnieżdżonych listach: jeśli item jest int, wypisz; jeśli list, wywołaj tę samą funkcję na item. Przy mapowaniu katalogów `os.listdir`, `isfile`, `isdir`, `stat` umożliwiają wypisanie nazw i rozmiarów plików w całym drzewie. Pomijaj symlinki lub śledź odwiedzone katalogi.

## OOP

Object-oriented programming grupuje stan i zachowanie w obiektach. Klasa jest logicznym szablonem kategorii, definiuje atrybuty i metody; obiekt jest konkretną instancją ze stanem. Atrybuty opisują cechy (kolor, rozmiar, cena), metody — czynności. Przykład droga: czarny kolor, żółte linie boczne, białe linie środkowe i szerokość pasa 8 ft; dla drogi dojazdowej metoda może zwrócić 4 ft. Przykład samochody: SUV, truck, sedan, van mają wspólne cechy (koła, kierownica, skrzynia), lecz różne wartości.

`class Car:` tworzy klasę. `__init__` inicjalizuje instancję po utworzeniu, zwyczajowo nazywany konstruktorem (technicznie tworzenie wykonuje __new__). `self` oznacza bieżącą instancję, przekazywaną automatycznie do metody. `self.color` i inne pola są atrybutami instancji, a nie zmiennymi lokalnymi funkcji. Wywołanie klasy przekazuje argumenty inicjalizatora; dostęp do atrybutu: `object.attribute`.

```python
class Van:
    def __init__(self, color, window_number, price):
        self.color = color
        self.window_number = window_number
        self.price = price
van1 = Van('blue', 4, 8000)
van2 = Van('yellow', 2, 7000)
print('van1 -', van1.color, van1.window_number)
print('van2 -', van2.color, van2.price)
```

Można przypisywać atrybuty do pustej instancji po utworzeniu, jeśli klasa na to pozwala, ale inicjalizator pozwala zapewnić wymagane pola od razu. Python pozwala traktować funkcje, klasy, liczby i pozostałe wartości jako obiekty. Modułowość ułatwia zmianę fragmentu bez przepisywania całego programu.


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
