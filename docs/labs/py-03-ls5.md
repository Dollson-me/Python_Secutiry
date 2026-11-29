# PY-03-LS5 — While and Conditions

**Przewidywany czas:** 30 — 50 min.

## Zadanie i instrukcja wykonania

1. Ustaw `money=50`, pustą listę `shopping_cart` i słownik Apple:5, Raspberry:10, Lemon:20.
2. W nieskończonej pętli sprawdź, czy pieniądze <=0. Jeśli tak, podziękuj i przerwij.
3. W przeciwnym razie poproś o owoc; `.title()` normalizuje pierwszą literę.
4. Sprawdź członkostwo w słowniku, zgłoś błąd dla nieznanego owocu.
5. Sprawdź, czy budżet wystarcza. Jeśli nie, wyświetl komunikat. Jeśli tak, dodaj owoc, odejmij cenę, wypisz koszyk i saldo.

## Rozwiązanie

```python
money = 50
shopping_cart = []
fruits = {"Apple": 5, "Raspberry": 10, "Lemon": 20}
while True:
    if money <= 0:
        print("Thank you!")
        break
    else:
        player_choice = input(f"Choose a fruit {fruits}: ").title()
        if player_choice in fruits:
            if money >= fruits[player_choice]:
                shopping_cart.append(player_choice)
                money -= fruits[player_choice]
                print(shopping_cart, money)
            else:
                print("You do not have enough money")
        else:
            print("Invalid fruit")
```

## Wyniki, wyjaśnienia i uwagi

Przykład: Lemon, Lemon, Raspberry → saldo 0 i zakończenie. Wybór spoza słownika nie zmienia salda.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Loops](../03-loops/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-03-ls5/solution.py)
