# Zakresy, namespace, magic main i zmienne specjalne


Scope (zakres) wyznacza dostępność nazw. Namespace to przestrzeń odwzorowująca nazwy na obiekty. Python rozpoznaje nazwy według LEGB (Local, Enclosing, Global, Builtins). Lokalne nazwy powstają w funkcji, globalne na poziomie modułu; globalne można odczytać wewnątrz funkcji bez deklaracji global. Przypisanie do tej samej nazwy domyślnie tworzy lokalną, chyba że zadeklarujemy `global`. `nonlocal` odwołuje się do nazwy w otaczającej funkcji. Modyfikowanie obiektu globalnego (np. append listy) to inna operacja niż przypisanie do nazwy. 

```python
name = 'dani'
def say_hi():
    print('Hi {}'.format(name))
say_hi()
```

Lokalna zmienna nie jest dostępna poza funkcją; próba odwołania do nieistniejącej nazwy → NameError. Użycie nazwy lokalnej przed przypisaniem → UnboundLocalError. Zwracanie danych funkcji zamiast globalnych zmian upraszcza testowanie.

## Moduł i punkt wejścia

`__name__` zawiera `__main__` dla bezpośrednio uruchomionego modułu, a jego nazwę podczas importu. Import wykonuje instrukcje modułu na najwyższym poziomie przy pierwszym załadowaniu, nie wykonuje ciał funkcji bez wywołania. Guard ogranicza automatyczne uruchomienie głównego kodu do wykonania bezpośredniego.

```python
import random
number = random.randint(1, 10)
def main():
    print(number)
if __name__ == '__main__':
    main()
```

Organizacja: importy, stałe, definicje funkcji/klas, funkcja main, guard na dole. Nie umieszczaj niepotrzebnych operacji I/O na najwyższym poziomie importowanego modułu. Moduł `message.py` może definiować main, a `launcher.py` wywołać `message.main()` — patrz lab PY-05-LS4.

| Nazwa specjalna | Znaczenie |
|---|---|
| `__name__` | Nazwa modułu, `__main__` przy uruchomieniu |
| `__file__` | Ścieżka pliku modułu, może nie istnieć w REPL |
| `__doc__` | Docstring modułu/funkcji/klasy |
| `__package__` | Informacja o pakiecie modułu |
| `__builtins__` | Dostęp do wbudowanych nazw (szczegół implementacji) |
| `__class__` | Klasa obiektu |
| `__dict__` | Przestrzeń nazw obiektu, jeśli ją posiada |
| `__slots__` | Deklaracja slotów atrybutów w klasie |

Przydatne przy debugowaniu i introspekcji; nie wszystkie obiekty mają `__dict__`. 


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
