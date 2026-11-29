# PY-04-LS2 — Error Handling

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Ustaw product=1. Pętla for ma 4 iteracje.
2. W try pobierz liczbę int, pomnóż product przez num.
3. W except wyświetl błąd, gdy wejście nie jest liczbą. Przetestuj liczbę i niepoprawne wejście.
4. Na końcu wypisz produkt, konwertując wynik do str. Przetestuj 1,2,3,4.

## Rozwiązanie

```python
product = 1
for i in range(4):
    try:
        num = int(input("Enter a number: "))
        product *= num
    except ValueError:
        print("The input is not a valid character")
print("The product of the 4 numbers is: " + str(product))
```

## Wyniki, wyjaśnienia i uwagi

1,2,3,4 → 24. Przy błędnym wejściu iteracja jest zużywana; jeżeli wymagane są cztery poprawne liczby, należy powtarzać pytanie.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-04-ls2/solution.py)
