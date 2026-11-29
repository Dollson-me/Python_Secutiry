# PY-05-LS1 — Calculator

**Przewidywany czas:** 15-25 min.

## Zadanie i instrukcja wykonania

1. Utwórz projekt i plik Python, pobierz dwie liczby i operator.
2. Napisz `add`, `sub`, `mult`, `div`: każda funkcja otrzymuje dwa parametry, buduje opis działania i zwraca sformatowany wynik.
3. W `calc()` utwórz słownik operator → funkcja. Pobierz właściwy obiekt funkcji przez indeksowanie i wywołaj go z dwiema liczbami.
4. Wypisz wynik; dodaj try, przechwyć KeyError dla niedozwolonego operatora oraz ZeroDivisionError.

## Rozwiązanie

```python
first_num = float(input('Enter first number: '))
second_num = float(input('Enter second number: '))
operator = input('Enter operator (+, -, *, /): ')
def add(num1, num2):
    description = '{} + {}'.format(num1, num2)
    return '{} = {}'.format(description, num1 + num2)
def sub(num1, num2):
    description = '{} - {}'.format(num1, num2)
    return '{} = {}'.format(description, num1 - num2)
def mult(num1, num2):
    description = '{} * {}'.format(num1, num2)
    return '{} = {}'.format(description, num1 * num2)
def div(num1, num2):
    description = '{} / {}'.format(num1, num2)
    return '{} = {}'.format(description, num1 / num2)
def calc():
    allowed_calculations = {'+': add, '-': sub, '*': mult, '/': div}
    try:
        result = allowed_calculations[operator](first_num, second_num)
        print(result)
    except KeyError:
        print("The parameter doesn't exist.")
    except ZeroDivisionError:
        print('Cannot divide by zero.')
calc()
```

## Wyniki, wyjaśnienia i uwagi

Nie należy wywoływać eval() na wejściu użytkownika. Słownik pozwala ograniczyć zbiór dozwolonych działań.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Functions](../05-functions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-05-ls1/solution.py)
