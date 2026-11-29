try:
    num1 = int(input("Enter a number: "))
    num2 = 0
    div = num1 / num2
    print(div)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except TypeError:
    print("Invalid type!")
except ValueError:
    print("Invalid number!")
