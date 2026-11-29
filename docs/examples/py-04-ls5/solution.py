import os
import subprocess
file_name = input('Enter a filename: ')
args = ['ping', '-n' if os.name == 'nt' else '-c', '4', '8.8.8.8']
with open(file_name + '.txt', 'a', encoding='utf-8') as file:
    result = subprocess.run(args, stdout=file, stderr=subprocess.STDOUT)
with open(file_name + '.txt', 'r', encoding='utf-8') as file:
    if 'ms' in file.read():
        print('You have an internet connection')
    else:
        print("You don't have an internet connection")
print('Exit code:', result.returncode)
