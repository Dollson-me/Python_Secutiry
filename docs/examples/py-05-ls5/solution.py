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
