# Platform, random, datetime, time i Base64


## platform

Pozwala uzyskać informacje o systemie i sprzęcie; przydatne do wyboru odpowiedniego polecenia, inwentaryzacji i sprawdzania ekspozycji na podatności. Nie należy zakładać, że wersja OS sama dowodzi podatności.

```python
import platform
print('Processor:', platform.processor())
print('Python compiler:', platform.python_compiler())
print('Operating system:', platform.system())
print('OS version:', platform.version())
print('Architecture:', platform.architecture())
```

`processor` zwraca opis procesora (może być pusty), `python_compiler` opis kompilatora użytego do budowy interpretera, `system` nazwę OS, `version` wersję, `architecture` krotkę bitowości i formatu. Nie zgaduj OS na podstawie pierwszej litery — Darwin to macOS.

## random

Generator pseudolosowy, przydatny do gier i symulacji. `randint(x,y)` losuje całkowitą z obu granicami, `randrange` działa na zakresie. Biblioteka wspiera rozkłady: jednostajny, normalny (Gaussa), lognormalny, wykładniczy, gamma i von Misesa dla kątów. Nie używa się random do tokenów bezpieczeństwa (uzupełnienie: moduł `secrets`).

```python
import random
user_guess = int(input('Guess a number between 1 to 10? '))
randG = random.randint(1, 10)
if randG != user_guess:
    print('Wrong guess, the number is', randG)
else:
    print('Nice guess!')
input('Press enter to throw the first dice...')
firstDice = random.randint(1, 6)
input('Press enter to throw the second dice...')
secondDice = random.randint(1, 6)
print('Result:', firstDice, secondDice)
```

## datetime i time

`datetime` zawiera klasy daty, czasu, przedziału (timedelta) i obiektów łączących datę z czasem. Data nie jest tekstem. Pola: year, month, day, hour, minute, second, microsecond. `datetime.now()` zwraca bieżący lokalny datetime; `strftime` formatuje, `strptime` parsuje. W logach preferuj jawny czas UTC lub strefę (uzupełnienie techniczne).

```python
import datetime
now = datetime.datetime.now()
print(now)
print(now.hour, now.minute, now.second)
print(datetime.time(10, 26, 0))
print(datetime.date(2018, 4, 1))
print(now.strftime('%d/%m/%Y'))
print(now.strftime('%H:%M:%S'))
print(datetime.datetime.now(datetime.timezone.utc).isoformat())
```

`%d` dzień, `%m` miesiąc, `%Y` rok, `%H` godzina 24h, `%M` minuta, `%S` sekunda. `time.sleep(5)` wstrzymuje bieżący wątek przez około 5 sekund.

## Base64 i Unicode

Kodowanie mapuje dane na inną reprezentację; nie zapewnia tajności. Base64 przedstawia bajty alfabetem A–Z, a–z, 0–9, `+`, `/`, dopełnia `=`; typowy stosunek długości 4:3. Python 3 rozróżnia str i bytes, dlatego `str.encode('utf-8')` → bytes, `bytes.decode('utf-8')` → str. Base64 `b64encode` i `b64decode` operują na danych binarnych (dekoder akceptuje też tekst ASCII).

```python
import base64
secret = 'Hello World!'
encoded = base64.b64encode(secret.encode('utf-8'))
print(encoded)  # b'SGVsbG8gV29ybGQh'
print(encoded.decode('ascii'))
print(base64.b64decode(encoded).decode('utf-8'))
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
