import os
import shutil
try:
    os.mkdir('test_dir')
except FileExistsError:
    print('Directory already exists')
with open(os.path.join('test_dir', 'test.txt'), 'a', encoding='utf-8') as file:
    file.write('Sample text\n')
path = input('Enter path: ')
file_name = input('Enter filename: ')
new_name = input('Enter new filename: ')
shutil.copyfile(os.path.join(path, file_name), os.path.join(path, new_name))
