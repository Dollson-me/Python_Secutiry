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
