# Parsowanie logów i analiza informacji


Parsing przekształca tekst w ustrukturyzowane wartości, które można filtrować i korelować. Log jest zapisem zdarzeń; pojedynczy wiersz może zawierać czas, OS, protokół, adres IP, komunikat. W analizie Blue Team ważne jest zachowanie oryginalnego czasu i źródła, możliwość ustalenia kolejności, eliminowanie nieistotnych danych bez utraty dowodów. Procedura: otwórz plik, iteruj po wierszach, wybierz interesujące rekordy, podziel według separatora (split), wyodrębnij pola, przedstaw wynik. 

```python
str1 = 'hello world'
newStr = str1.split(' ')
print("that's the list we get from split", newStr)
for word in newStr:
    if word == 'world':
        print("found the word 'world' :)")
```

Przykład FTP: wybierz wiersze z FTP, wypisz tylko datę i system. Wyniki demonstracyjne obejmują 18/12/19 oraz macos i win10. Poniżej samodzielny przykład z jawnym formatem danych (rekonstrukcja, ponieważ nie ma osobnego pliku logu):

```python
sample = ['18/12/19,linux,FTP', '18/12/19,macos,FTP', '18/12/19,win10,FTP', '18/12/19,linux,HTTP']
for line in sample:
    parsed = line.strip().split(',')
    if len(parsed) >= 3 and parsed[2] == 'FTP':
        print('date : {} , os : {}'.format(parsed[0], parsed[1]))
```

Wariant plikowy: `with open('log.txt', encoding='utf-8') as file: ... for line in file`. Uzupełnienie: dla CSV z cudzysłowami stosuj `csv.reader`, dla JSON `json.loads`, dla ustrukturyzowanych logów waliduj długość i typy pól; zwykłe wyszukiwanie tekstowe może dać fałszywe trafienia. `logging` służy do zapisywania komunikatów programu z poziomami DEBUG, INFO, WARNING, ERROR, CRITICAL.

```python
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logging.info('Parsing started')
logging.warning('Unexpected field count')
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
