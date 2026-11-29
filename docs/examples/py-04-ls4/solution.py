import os
path = input('Enter file path: ')
filename = input('Enter filename: ')
file = open(os.path.join(path, filename), 'r', encoding='utf-8')
for line in file:
    print(line, end='')
file.close()
