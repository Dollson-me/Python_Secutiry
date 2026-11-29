product = 1
for i in range(4):
    try:
        num = int(input("Enter a number: "))
        product *= num
    except ValueError:
        print("The input is not a valid character")
print("The product of the 4 numbers is: " + str(product))
