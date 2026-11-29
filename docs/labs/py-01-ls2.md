# PY-01-LS2 — Comments and Print

**Przewidywany czas:** 10-15 min.

## Zadanie i instrukcja wykonania

1. Otwórz `main.py`. Usuń czerwony breakpoint z linii 9; uruchom zieloną strzałką. Wynik: `Hi, PyCharm`.
2. Zamień argument `PyCharm` na własne imię (np. John), uruchom ponownie. Znajdź `Hi` w ciele funkcji, osobno od argumentu. Definicja funkcji tworzy obiekt funkcji; wykonanie jej ciała następuje po wywołaniu z sekcji `if __name__ == '__main__'`.
3. Utwórz `Hello_World.py` i dodaj `print("Hello World!")`. Zielona strzałka może uruchomić poprzednią konfigurację; prawy przycisk w edytorze → Run 'Hello_World'.
4. Dodaj komentarz opisujący działanie programu, uruchom ponownie. Wynik nie zmieni się. Wyjaśnij rolę komentarzy w dokumentacji kodu.
5. Utwórz kolejny plik, wypisz `I'm a Programmer`, dodaj tekst wieloliniowy opisujący tworzenie pliku Python; uruchom Shift+F10.

## Rozwiązanie

**`main.py`**

```python
def print_hi(name):
    print(f'Hi, {name}')

if __name__ == '__main__':
    print_hi('John')
```

**`Hello_World.py`**

```python
# This program will print to the console the string "Hello World!"
print("Hello World!")
```

**`programmer.py`**

```python
print("I'm a Programmer")
"""Kliknij projekt prawym przyciskiem, wybierz New > Python File,
nazwij plik, napisz kod i uruchom go."""
```

## Wyniki, wyjaśnienia i uwagi

Utwórz trzy odrębne pliki w IDE. Potrójny cudzysłów tworzy literał tekstowy, nie komentarz składniowy.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Introduction to Programming](../01-introduction/index.md)

## Kod do pobrania / uruchomienia

- [`main.py`](../examples/py-01-ls2/main.py)
- [`Hello_World.py`](../examples/py-01-ls2/Hello_World.py)
- [`programmer.py`](../examples/py-01-ls2/programmer.py)
