from io import UnsupportedOperation
try:
    with open('file.txt', 'r', encoding='utf-8') as text:
        text.write('Test')
except UnsupportedOperation:
    print('Cannot write to a file in read mode')

try:
    file = open('file.txt', 'a', encoding='utf-8')
    try:
        while True:
            message = input('Enter text or exit: ')
            if message.lower() == 'exit':
                break
            file.write(message + '\n')
    finally:
        file.close()
except OSError as error:
    print(error)
