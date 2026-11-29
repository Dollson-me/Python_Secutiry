# Command & Function Reference

## CLI

| Polecenie | Funkcja |
|---|---|
| `py --version`, `python3 --version` | Sprawdzenie wersji interpretera |
| `py`, `python3` | Interaktywny interpreter |
| `python script.py` | Uruchom skrypt |
| `python -m venv .venv` | Utwórz venv |
| `python -m pip install scapy paramiko` | Zainstaluj pakiety w wybranym interpreterze |
| `whoami` | Bieżące konto |
| `ipconfig` / `ifconfig` / `ip a` | Adresacja i interfejsy |
| `ping 8.8.8.8` / `ping -c 4 8.8.8.8` | Test ICMP Windows / UNIX |
| `arp -a` | Tablica ARP |
| `netcat -v IP PORT` | Test klienta TCP w sieci labowej |
| `nc -lvp PORT` | Listener TCP; flagi zależne od wariantu |
| `copy` / `cp` | Kopiowanie pliku Windows / UNIX |
| `>` / `>>` | Przekierowanie stdout: nadpisanie / dopisanie |

## Funkcje wbudowane i składnia

| Element | Funkcja |
|---|---|
| `print(*objects, sep=' ', end='\n')` | Wyświetlanie |
| `input(prompt)` | Odczyt tekstu z wejścia |
| `int`, `float`, `str`, `bool`, `bytes` | Konwersje typów |
| `type(obj)`, `dir(obj)` | Typ i introspekcja |
| `bin(n)`, `format(n,'08b')` | Reprezentacja binarna |
| `len(obj)` | Liczba elementów |
| `range(start,stop,step)` | Sekwencja liczb, stop wyłączny |
| `round(n, digits)` | Zaokrąglenie |
| `dict`, `list`, `tuple`, `set` | Konstrukcja kolekcji |
| `if` / `elif` / `else` | Warunkowe gałęzie |
| `for` / `while` | Iteracje |
| `break` / `continue` / `pass` | Przerwanie / pominięcie / pusty blok |
| `try` / `except` / `else` / `finally` | Obsługa wyjątków |
| `raise` | Zgłoszenie wyjątku |
| `def` / `return` | Definicja i zwrot funkcji |
| `global` / `nonlocal` | Przypisanie w innym zakresie |
| `class`, `__init__`, `self` | Klasa i inicjalizacja instancji |
| `import`, `from ... import ...` | Ładowanie modułów |
| `if __name__ == '__main__'` | Punkt wejścia |
| `del` | Usunięcie nazwy, elementu lub klucza |

## Metody obiektów

| Metoda | Działanie |
|---|---|
| `str.format`, `%s`, `%d`, f-string | Formatowanie |
| `split`, `splitlines`, `join` | Rozdzielanie / łączenie tekstu |
| `lower`, `upper`, `title`, `strip` | Normalizacja tekstu |
| `encode`, `decode` | Konwersja str ↔ bytes |
| `list.append`, `list.remove` | Dodanie / usunięcie pierwszej wartości |
| `dict.keys`, `dict.values`, `dict.items` | Widoki kluczy, wartości, par |
| `dict.get`, `dict.clear`, `dict.update` | Odczyt z default, czyszczenie, aktualizacja |
| `open`, `read`, `readline`, `readlines` | Otwarcie i odczyt pliku |
| `write`, `flush`, `close`, `seek`, `tell` | Zapis, bufor, zwalnianie i pozycja |
| `with open(...) as file` | Menedżer kontekstu |

## Moduły

| Funkcja | Działanie |
|---|---|
| `os.system`, `os.popen` | Powłoka / stdout polecenia |
| `os.getcwd`, `os.chdir`, `os.listdir` | Katalog roboczy, zmiana, zawartość |
| `os.mkdir`, `os.rmdir`, `os.rename` | Utworzenie, usunięcie pustego katalogu, zmiana nazwy |
| `os.walk`, `os.stat` | Drzewo katalogów i metadane |
| `os.path.curdir`, `exists`, `isfile`, `isdir`, `getsize`, `join` | Ścieżki i testy |
| `sys.platform`, `sys.exit` | Platforma i status zakończenia |
| `platform.processor`, `python_compiler`, `system`, `version`, `architecture` | Informacje systemowe |
| `random.randint`, `randrange` | Pseudolosowe liczby całkowite |
| `datetime.datetime.now`, `datetime.date`, `datetime.time`, `strftime` | Daty, godziny, format |
| `time.sleep` | Opóźnienie |
| `math.pi` | Stała π |
| `base64.b64encode`, `b64decode` | Base64 |
| `logging.basicConfig`, `info`, `warning`, `error` | Konfiguracja i zdarzenia |
| `socket.socket`, `bind`, `listen`, `accept`, `connect`, `close` | Obsługa gniazda TCP |
| `socket.send`, `sendall`, `recv`, `settimeout` | Transfer i timeout |
| Scapy: `IP`, `TCP`, `ICMP`, `RandShort`, `sr`, `sr1`, `haslayer`, `conf.verb` | Tworzenie/analiza pakietów w laboratorium |
| Paramiko: `SSHClient`, `connect`, `close`, `AuthenticationException` | Klient SSH i obsługa błędu uwierzytelniania |

Dalsze przykłady, parametry i ograniczenia są rozwinięte w rozdziałach tematycznych.

[← Indeks wiedzy](../index.md)
