import os
import sys
line = '-' * 30
system = sys.platform
print('System: {}'.format(system))
root_folder = input('Enter directory path: ')
def mapper(path):
    try:
        for item in os.listdir(path):
            full_path = os.path.join(path, item)
            if os.path.islink(full_path):
                print('Symlink:', full_path)
            elif os.path.isfile(full_path):
                size = os.stat(full_path).st_size
                print('{}: {} bytes'.format(full_path, size))
            elif os.path.isdir(full_path):
                print('{} {} {}'.format(line, item, line))
                mapper(full_path)
            else:
                print('Unknown object:', full_path)
    except OSError as error:
        print(error)
mapper(root_folder)
