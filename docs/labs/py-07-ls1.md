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
import os
import time
from datetime import datetime


def arp_table_extraction():
    arp_table = os.popen("arp -a").read()
    arp_table_lines = arp_table.splitlines()
    addresses = {}
    for line in arp_table_lines:
        if "ff-ff-ff-ff-ff-ff" in line or "ff:ff:ff:ff:ff:ff" in line:
            break
        if arp_table_lines.index(line) > 2:
            ip, mac, _type = line.split()
            addresses[ip] = mac

    identify_duplication(addresses)


def identify_duplication(addresses):
    tmp_mac_lst = []
    print("Scanning...")
    time.sleep(3)
    for mac in addresses.values():
        if mac in tmp_mac_lst:
            print("Finished scanning")
            create_log("Arp Spoofed!\nThe address is:" + mac)
            break
        tmp_mac_lst.append(mac)


def create_log(message):
    print("Generating logs...")
    time.sleep(3)
    date = datetime.now()
    with open("log.txt", "a") as log:
        log.write(message + "\nDate: {}\n\n".format(date))
    print("The event is logged in log.txt")


if __name__ == "__main__":
    arp_table_extraction()

```

## Wyniki, wyjaśnienia i uwagi

Wynik laboratoryjny: MAC `08-00-27-1b-40-96`. Duplikat MAC jest wskaźnikiem wymagającym weryfikacji, nie jednoznacznym dowodem ataku (proxy ARP, HA, wiele IP na jednym interfejsie). Kod jest rekonstrukcją z poprawionym filtrowaniem, przeznaczony głównie dla formatu Windows `arp -a`; format Linux/macOS może wymagać innego parsera. Nie odtwarzano aktywnej procedury zatruwania ARP.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Python for Security](../07-python-for-security/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-07-ls1/solution.py)
