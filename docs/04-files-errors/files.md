# System plików: open, tryby, read, write, close


Plik tekstowy reprezentuje znaki w określonym kodowaniu, binarny — surowe bajty (np. obraz, muzyka). `open(path, mode)` zwraca obiekt pliku; tryb opisuje zamierzoną operację, nie nadaje uprawnień OS. Nie trzeba importować biblioteki do podstawowego otwierania. Ścieżka względna jest liczona względem CWD, niekoniecznie folderu skryptu. W PyCharm utwórz plik przez New → File albo skopiuj go do projektu.

| Tryb | Odczyt | Zapis | Zachowanie |
|---|---|---|---|
| r / rt | tak | nie | wymaga istniejącego pliku |
| rb | tak | nie | binarnie |
| r+ / rb+ | tak | tak | wymaga pliku, nie zeruje |
| w / wt | nie | tak | tworzy lub zeruje |
| wb | nie | tak | binarnie, tworzy/zeruje |
| w+ / wb+ | tak | tak | tworzy/zeruje |
| a / at | nie | tak | tworzy/dopisuje na koniec |
| ab | nie | tak | binarnie, dopisuje |
| a+ / ab+ | tak | tak | dopisuje, odczyt możliwy po seek |
| x | nie | tak | tworzy wyłącznie nowy; istniejący → FileExistsError |

`b` wybiera bytes; `t` tekst (domyślnie); `+` aktualizacja (odczyt i zapis). `read(n)` czyta najwyżej n znaków w trybie tekstowym lub n bajtów w binarnym, bez n do EOF. `readline(n)` czyta jeden wiersz lub najwyżej n znaków/bajtów; `readlines()` zwraca listę wierszy. Spacja liczy się jako znak. Iteracja po pliku nie wymaga ładowania go w całości. `write(s)` zapisuje i zwraca liczbę znaków/bajtów, nie dodaje automatycznie nowej linii. `close()` opróżnia bufor i zwalnia uchwyt, `flush()` opróżnia bufor bez zamykania (nie gwarantuje trwałego zapisu fizycznego). `seek(0)` wraca na początek; `tell()` podaje pozycję. `with open(...) as file` zamyka plik także przy wyjątku.

```python
with open('myfile.txt', 'w', encoding='utf-8') as file:
    file.write('this is line 1\nthis is line 2\nthis is line 3\nthis is line 4\nthis is line 5\n')
with open('myfile.txt', 'r', encoding='utf-8') as file:
    print(file.read())
with open('myfile.txt', 'r', encoding='utf-8') as file:
    print(file.readline(5))  # 'this '
    file.seek(0)
    print(file.readline(), file.readline(), file.readline())
with open('myfile.txt', 'a', encoding='utf-8') as file:
    file.write('I set this line into the file\n')
    file.flush()
```

W przeciwieństwie do `w`, `a` zachowuje wcześniejszą zawartość. `r` dla nieistniejącego pliku → FileNotFoundError. `write()` na pliku `r` → io.UnsupportedOperation. Zamknięty plik nie może być ponownie używany bez otwarcia. Odczyt binarny:

```python
with open('myfile.txt', 'rb') as file:
    raw = file.read(16)
    print(raw.hex())
```


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-04-LS1 — Try & Except Practice](../labs/py-04-ls1.md)
- [PY-04-LS2 — Error Handling](../labs/py-04-ls2.md)
- [PY-04-LS3 — Handling Files](../labs/py-04-ls3.md)
- [PY-04-LS4 — Extracting Lines](../labs/py-04-ls4.md)
- [PY-04-LS5 — OS Module & Open Function](../labs/py-04-ls5.md)
- [PY-04-LS6 — OS Module](../labs/py-04-ls6.md)
- [PY-04-LS7 — Encoding & Decoding the Secret](../labs/py-04-ls7.md)
- [PY-04-LS8 — Copying Files](../labs/py-04-ls8.md)
- [PY-04-LS9 — Open Questions](../labs/py-04-ls9.md)
