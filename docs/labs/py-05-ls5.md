# PY-05-LS5 — Bullseye

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

1. Zaimportuj random. Zdefiniuj generate_random, wylosuj całkowitą liczbę od 1 do 10 i ją zwróć.
2. W main pobierz typowaną na int liczbę gracza. Wywołaj generate_random i porównaj wyniki.
3. Wypisz sukces, jeśli liczby się zgadzają, lub porażkę. Wywołaj main tylko przy bezpośrednim uruchomieniu.

## Rozwiązanie

```python
import random
def generate_random():
    number = random.randint(1, 10)
    return number
def main():
    guessed_number = int(input('Guess a number: '))
    random_number = generate_random()
    if guessed_number == random_number:
        print('Success!')
    else:
        print('Unsuccessful!')
if __name__ == '__main__':
    main()
```

## Wyniki, wyjaśnienia i uwagi

randint(1,10) uwzględnia obie granice. Random nie jest kryptograficznym generatorem losowym.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls5/solution.py)
