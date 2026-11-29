# Operatory i warunki


## Logika boolowska

| A | B | AND | OR | XOR |
|---|---|---|---|---|
| False | False | False | False | False |
| False | True | False | True | True |
| True | False | False | True | True |
| True | True | True | True | False |

`not` odwraca prawdziwość; `and` wymaga obu warunków, `or` co najmniej jednego, XOR dokładnie jednego (dla bool można użyć `^` lub `a != b`). Python `and` i `or` stosują short-circuit i mogą zwrócić sam operand, nie bool. Operatory porównania: `>`, `<`, `>=`, `<=`, `==`, `!=`. Przykłady `18 < 15` False, `15 > 15` False, `'David' == 'David'` True, `'Cat' != 'Cat'` False. `in` sprawdza członkostwo.

| Symbol | Działanie | Przykład |
|---|---|---|
| = | Przypisanie | `x=5` |
| += / -= | Zwiększ / zmniejsz | `x+=1` |
| + / - | Dodawanie / odejmowanie | `5+2`, `5-2` |
| * / ** | Mnożenie / potęga | `5*2`, `5**2` |
| / | Dzielenie zwykłe | `5/2` = 2.5 |
| // | Dzielenie z zaokrągleniem w dół | `5//2` = 2 |
| % | Modulo | `5%2` = 1 |

## Sterowanie przepływem

`if` wykonuje blok dla prawdziwego warunku, opcjonalne `elif` sprawdza kolejny warunek tylko gdy poprzednie są fałszywe; pojedyncze opcjonalne `else` obejmuje resztę. Można zagnieżdżać warunki. Oddzielne `if` są sprawdzane niezależnie.

```python
num1, num2 = 10, 20
if num1 > num2:
    print('The number is greater')
elif num1 == num2:
    print('The numbers are equal')
else:
    print('The second number is greater and not equal to the first number')
```

Przykład wadliwego zakresu: `if age < 18`, `if age > 18 and age <=40`, `if age >40 and age <=70`, `if age >=70`. Dla 18 brak wyniku, dla 70 dwa wyniki. Uporządkowana alternatywa:

```python
age = 18
if age < 0:
    print('Invalid age')
elif age <= 18:
    print('Young person')
elif age <= 40:
    print('Adult')
elif age <= 70:
    print('Getting wiser')
else:
    print('You look fantastic!')
```

Switch/case w innych językach służy do wyboru jednej gałęzi, często ma domyślny przypadek. Historyczny Python nie miał switch; od Python 3.10 dostępny jest `match`/`case` (pattern matching, nie identyczny z klasycznym switch).


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-02-LS1 — Working with User Input](../labs/py-02-ls1.md)
- [PY-02-LS2 — Basic Conditions](../labs/py-02-ls2.md)
- [PY-02-LS3 — Advanced Conditions](../labs/py-02-ls3.md)
- [PY-02-LS4 — Dictionary Lab](../labs/py-02-ls4.md)
- [PY-02-LS5 — IP Address to Binary Converter](../labs/py-02-ls5.md)
- [PY-02-LS6 — Data Structure](../labs/py-02-ls6.md)
