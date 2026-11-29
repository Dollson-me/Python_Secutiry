# Manipulacja tekstem i adresami IPv4


String jest niemodyfikowalną sekwencją znaków Unicode. Concatenation łączy przez `+`; substring/slicing wybiera część tekstu (stop wyłączny); `split(sep)` zamienia tekst na listę, domyślnie dzieląc po białych znakach. Delimiter to separator, np. przecinek w CSV lub kropka w IPv4. `join` wykonuje odwrotne składanie. `.lower()`, `.upper()`, `.title()` zmieniają reprezentację wielkości liter; `.strip()` usuwa skrajne białe znaki. `splitlines()` rozdziela wiersze bez końców linii.

```python
firstName, lastName = 'John', 'Doe'
add = firstName + ' ' + lastName
print(add, firstName[0] + lastName[0])
print(add.split('Doe'))  # ['John ', '']
firstStr = 'Hello'
print(firstStr[2], firstStr[2:5], firstStr[0:5:2]) # l llo Hlo
print('Hello World!'.split(' '))
print('Hello World!'.split('l'))
```

IPv4 ma 32 bity w czterech oktetach 0–255. `bin(10)` daje `'0b1010'`, `bin(192)[2:]` daje `'11000000'`. `format(5, '08b')` daje `'00000101'`. W labie każdy oktet oddzielnie konwertuje się do int i bin. Walidacja dodatkowa:

```python
import ipaddress
address = ipaddress.IPv4Address('192.168.1.5')
print('.'.join(format(int(x), '08b') for x in str(address).split('.')))
```


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-02-LS1 — Working with User Input](../labs/py-02-ls1.md)
- [PY-02-LS2 — Basic Conditions](../labs/py-02-ls2.md)
- [PY-02-LS3 — Advanced Conditions](../labs/py-02-ls3.md)
- [PY-02-LS4 — Dictionary Lab](../labs/py-02-ls4.md)
- [PY-02-LS5 — IP Address to Binary Converter](../labs/py-02-ls5.md)
- [PY-02-LS6 — Data Structure](../labs/py-02-ls6.md)
