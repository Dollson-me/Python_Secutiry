def return_list():
    return [1, 2, 3]
def return_tuple():
    return 1, 2, 3
def return_dict():
    return {'a': 1, 'b': 2}
for result in (return_list(), return_tuple(), return_dict()):
    print(result, type(result))
