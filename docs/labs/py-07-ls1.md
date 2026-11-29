# PY-07-LS1 — ARP Spoof Detector

**Przewidywany czas:** 2-4 godz.

## Zadanie i instrukcja wykonania

**Scenariusz:** firma HackRS doświadcza niskiej przepustowości i rozłączeń. Podejrzenie MiTM; detektor ma analizować tablicę ARP stacji, wyszukiwać powtórzone MAC i logować zdarzenia.

### Task 1 — ARP Table Extraction

Pobierz wynik `arp -a` przez os.popen().read(), podziel na wiersze `splitlines()`. Zbuduj słownik IP → MAC; pomiń nagłówki interfejsu i broadcast. Windows ma wiersze IP, MAC, typ.

### Task 2 — wykrywanie duplikacji

Przekaż słownik do funkcji identyfikacji, przechodź przez wartości i porównuj ze zgromadzonymi MAC; dla duplikatu wypisz ostrzeżenie. W ćwiczeniu użyto `time.sleep(3)` do demonstracji opóźnienia.

### Task 3 — logging

Zdefiniuj create_log(message), pobierz datetime.now(), otwórz plik log w trybie append, zapisz komunikat i datę. Użyj strażnika `if __name__ == '__main__'`.

### Task 4 — test

Przygotuj Kali Live (VirtualBox, RAM 2048 MB, VHD dynamiczny 50 GB lub 20 GB, ISO 2019.3). Zamiast generować realny konflikt ARP w sieci, użyj izolowanego testu z syntetyczną tablicą zawierającą dwa IP dla jednego MAC. Zweryfikuj komunikat i wpis z datą.

## Rozwiązanie

```python
import re
import os
from datetime import datetime

def arp_table_extraction(text=None):
    if text is None:
        text = os.popen('arp -a').read()
    addresses = {}
    for line in text.splitlines():
        found = re.search(r'(\d+\.\d+\.\d+\.\d+)\s+((?:[0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2})', line)
        if found:
            ip, mac = found.groups()
            mac = mac.lower().replace(':', '-')
            if mac != 'ff-ff-ff-ff-ff-ff':
                addresses[ip] = mac
    return addresses

def create_log(message):
    with open('log.txt', 'a', encoding='utf-8') as log:
        log.write(message + '\nDate: {}\n'.format(datetime.now()))

def identify_duplication(addresses):
    tmp_mac_lst = []
    for mac in addresses.values():
        if mac in tmp_mac_lst:
            message = 'Arp Spoofed!\nThe address is:' + mac
            print(message)
            create_log(message)
        tmp_mac_lst.append(mac)

if __name__ == '__main__':
    sample = '10.0.0.1 08-00-27-1b-40-96 dynamic\n10.0.0.10 08-00-27-1b-40-96 dynamic'
    identify_duplication(arp_table_extraction(sample))
```

## Wyniki, wyjaśnienia i uwagi

Wynik laboratoryjny: MAC `08-00-27-1b-40-96`, wpisy z datą 2020-12-06. Duplikat MAC jest wskaźnikiem wymagającym weryfikacji, nie jednoznacznym dowodem ataku (proxy ARP, HA, wiele IP na jednym interfejsie). Kod jest rekonstrukcją z poprawionym filtrowaniem, przeznaczony głównie dla formatu Windows `arp -a`; format Linux/macOS może wymagać innego parsera. Nie odtwarzano aktywnej procedury zatruwania ARP.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Python for Security](../07-python-for-security/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-07-ls1/solution.py)
