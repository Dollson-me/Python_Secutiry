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
