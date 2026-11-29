import os
import datetime
while True:
    try:
        print('Current directory: ' + os.getcwd())
        new_dir_name = input('Enter directory name: ')
        os.mkdir(new_dir_name)
        os.chdir(new_dir_name)
        print('Current directory: ' + os.getcwd())
        if os.path.isdir(os.getcwd()):
            file_name = input('Enter file name: ')
            with open('{}.txt'.format(file_name), 'w+', encoding='utf-8') as new_file:
                new_file.write('File created at ' + str(datetime.datetime.now()))
            print('File created successfully')
            print(os.listdir())
            break
    except OSError as error:
        print(error)
        break
