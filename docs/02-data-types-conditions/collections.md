# Struktury danych: list, tuple, dict, set


Struktura danych organizuje i przechowuje informacje, definiując sposób dostępu i operacji. Struktury mogą zawierać inne struktury, np. listę słowników. Indeksy sekwencji zaczynają się od zera; `-1` to ostatni element.

## Dictionary

Słownik mapuje unikalne, hashowalne klucze na wartości. W Python 3.7+ zachowuje kolejność wstawiania (starsze materiały opisywały go jako nieuporządkowany). Zapis `{key: value}`, konstruktor `dict()`. Wartości mogą mieć różne typy.

```python
myValue = dict()
myValue['Age'] = 30
myDiction = {'Name': 'John', 'Age': '24'}
print(myDiction.keys())
print(myDiction.values())
print(myDiction.items())
print(myDiction.get('Age'))
myDiction['Weight'] = 88
del myDiction['Age']
print(myDiction)
print(dir(myDiction))
myDiction.clear()
```

keys/values/items zwracają widoki (items pary w krotkach); get(key, default) zwraca wartość lub default zamiast KeyError; indeksowanie nieznanego klucza zgłasza KeyError; `del` usuwa parę, `clear()` wszystkie pary; `dir()` podaje nazwy atrybutów/metod. `.update()` aktualizuje lub dodaje klucze.

## Tuple

Krotka to uporządkowana niemodyfikowalna sekwencja. Nie można przypisać nowego elementu, usunąć go ani append; zawarte obiekty mutowalne mogą jednak ulec zmianie. Jest zwykle oszczędniejsza pamięciowo od listy. Zapis `(1, 2.0, 'hi')`, jednoelementowa `(1,)`. Można indeksować i rozpakować.

```python
my_tuple = (1, 2.0, 'hi')
print(my_tuple[0], my_tuple[2])
check1, check2, check3 = my_tuple
print(check1, check3)
print(list(my_tuple), tuple([1, 2]))
```

## List

Lista to uporządkowana mutowalna sekwencja zapisana w `[]`. Obsługuje indeksy, slicing `[start:stop:step]`, zmianę i usuwanie. `append` dodaje jeden obiekt na koniec, `remove` usuwa pierwsze dopasowanie, `del` usuwa po indeksie.

```python
list1 = ['Mercedes','Ferrari','BMW','Bentley']
list2 = ['Blue','Red','Silver','Black']
print('The car is {} and the color is {}'.format(list1[1], list2[3]))
list1[0] = 'Nissan'
list2[2] = 'Brown'
del list1[3]
del list2[0]
print(list1, list2)
animals = ['Otter','Cat','Suricata','Ferret']
animals.append('Parrot')
animals.remove('Cat')
print(animals)
nestedList = ['wolf', ['cat','dog'], 'mouse']
nestedList[1].append('bird')
print(nestedList)
```

## Set

Zbiór przechowuje unikalne hashowalne elementy bez gwarantowanej kolejności. `{1,2}` lub `set()` dla pustego. Służy do członkostwa i deduplikacji; `add`, `discard`, unia `|`, przecięcie `&`, różnica `-`. Nie używa się indeksów. 

```python
nestedDS = ['hello', {'name':'John','age':24}, ['one','two']]
print(nestedDS[1]['name'])
nestedDS[2].append('three')
print(nestedDS[2])
print(set([1,1,2]))
```


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-02-LS1 — Working with User Input](../labs/py-02-ls1.md)
- [PY-02-LS2 — Basic Conditions](../labs/py-02-ls2.md)
- [PY-02-LS3 — Advanced Conditions](../labs/py-02-ls3.md)
- [PY-02-LS4 — Dictionary Lab](../labs/py-02-ls4.md)
- [PY-02-LS5 — IP Address to Binary Converter](../labs/py-02-ls5.md)
- [PY-02-LS6 — Data Structure](../labs/py-02-ls6.md)
