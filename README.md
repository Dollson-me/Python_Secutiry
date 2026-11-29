# Python Security — Blue Team Knowledge Base

Samodzielna baza wiedzy o Pythonie: od podstaw programowania i środowiska przez pliki, funkcje i komunikację sieciową po analizę bezpieczeństwa. Każdy dział obejmuje definicje, przykłady i laboratoria. Ćwiczenia wykonuj w odizolowanym środowisku z własnymi danymi. Wersje historyczne i rekonstrukcje są oznaczone; nie należy traktować przykładowych kodów jako produkcyjnych.

## Nawigacja

- [Learning Path](LEARNING-PATH.md)
- [Wszystkie laboratoria](docs/labs/index.md)
- [Projekty końcowe](docs/projects/index.md)

| Dział | Wiedza |
|---|---|
| 01 | [Introduction to Programming](docs/01-introduction/index.md) |
| 02 | [Data Types & Conditions](docs/02-data-types-conditions/index.md) |
| 03 | [Loops](docs/03-loops/index.md) |
| 04 | [File System & Error Handling](docs/04-files-errors/index.md) |
| 05 | [Functions](docs/05-functions/index.md) |
| 06 | [Network Communication](docs/06-network-communication/index.md) |
| 07 | [Python for Security](docs/07-python-for-security/index.md) |

- [Skrypty Python (.py)](docs/examples/index.md)

## Reference

- [Indeks funkcji i komend](docs/reference/commands.md)
- [Słownik pojęć](docs/reference/glossary.md)
- [Protokoły i porty](docs/reference/protocols-ports.md)
- [Narzędzia](docs/reference/tools.md)
- [Odnośniki](docs/reference/resources.md)

## Programy, środowiska i technologie

| Nazwa | Przeznaczenie |
|---|---|
| Python 3 / CPython | Interpreter, bytecode, standard library |
| Python 2 | Legacy; nie używać do nowych skryptów |
| Jython | Implementacja dla JVM |
| IronPython | Implementacja .NET |
| PyCharm / JetBrains | IDE, projekt, venv, debug, pakiety |
| IDLE | Shell i edytor Python |
| CMD / PowerShell / Terminal | CLI, polecenia systemowe, uruchamianie skryptów |
| pip / PyPI / venv | Instalacja zależności i izolacja projektu |
| VirtualBox | VM i izolowana sieć laboratoryjna |
| Kali Linux Live | Środowisko testowe, Netcat, ip a |
| Windows / macOS / Linux / UNIX | Platformy wykonawcze |
| Netcat (nc, netcat) | Nasłuch i testowanie TCP/UDP |
| Scapy | Pakiety, warstwy IP/TCP/ICMP |
| Paramiko | SSH2, klient i transport |
| OpenSSH for Windows | Serwer SSH w VM testowej |
| Wireshark / Npcap | Analiza ruchu i dostęp pakietowy (Npcap: uzupełnienie) |
| Cywar / HackerU | Ćwiczenia Troll, Blocks, Fireflies |
| Canvas / Hackampus | Środowisko kursowe, instalatory i materiały |
| C / C++ / C# / Java / Swift / PHP / JavaScript / ActionScript / LISP | Języki porównawcze |
| JVM / .NET | Platformy wykonawcze |
| SIEM | Korelacja i automatyzacja zdarzeń |
| MkDocs / GitHub | Publikowanie wiki (uzupełnienie) |

## Moduły i biblioteki Python

| Moduł | Zastosowanie |
|---|---|
| `os` | System plików i procesy |
| `sys` | Platforma, argumenty, exit |
| `platform` | Informacje o OS i sprzęcie |
| `random` | Losowość niekryptograficzna |
| `datetime / time` | Daty, formaty, opóźnienie |
| `base64` | Kodowanie bajtów |
| `socket` | TCP/UDP i IPC |
| `math` | pi i obliczenia |
| `signal` | Sygnały OS |
| `logging` | Poziomy i format logów |
| `scapy / paramiko` | Pakiety i SSH |
| `subprocess / shutil / io / re / ipaddress` | Uzupełnienia: bezpieczne procesy, kopie, błędy I/O, parsery, IPv4 |

## Odnośniki techniczne

- [Python downloads](https://www.python.org/downloads/)
- [PyCharm downloads](https://www.jetbrains.com/pycharm/download/)
- [Python modules](https://docs.python.org/3/tutorial/modules.html)
- [Python exceptions](https://docs.python.org/3/library/exceptions.html)
- [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
- [Base64](https://docs.python.org/3/library/base64.html)
- [Datetime](https://docs.python.org/3/library/datetime.html)
- [Platform](https://docs.python.org/3/library/platform.html)
- [Random — randrange](https://docs.python.org/3/library/random.html#random.randrange)
- [OS — stat](https://docs.python.org/3/library/os.html#os.stat)
- [Sockets](https://docs.python.org/3/library/socket.html)
- [W3Schools — files](https://www.w3schools.com/python/python_file_handling.asp)
- [W3Schools — functions](https://www.w3schools.com/python/python_functions.asp)
- [Python for Beginners — OS](https://www.pythonforbeginners.com/os/pythons-os-module)
- [JournalDev — OS functions](https://www.journaldev.com/30205/python-os-library-functions)
- [JournalDev — encode/decode](https://www.journaldev.com/23617/python-string-encode-decode)
- [Programiz — current datetime](https://www.programiz.com/python-programming/datetime/current-datetime)
- [Python textbook — variables and scope](https://python-textbok.readthedocs.io/en/1.0/Variables_and_Scope.html)
- [GeeksforGeeks — namespaces and scope](https://www.geeksforgeeks.org/namespaces-and-scope-in-python/)
- [Educative — None keyword](https://www.educative.io/edpresso/what-is-the-none-keyword-in-python)
- [Medium — when to loop/recurse](https://medium.com/better-programming/when-to-loop-when-to-recurse-b786ad8977de)
- [Real Python — OOP](https://realpython.com/python3-object-oriented-programming/)
- [Real Python — sockets](https://realpython.com/python-sockets/)
- [Pythontic — socket.listen](https://pythontic.com/modules/socket/listen)
- [Tru64 UNIX — socket buffer](https://www3.physnet.uni-hamburg.de/physnet/Tru64-Unix/HTML/APS2WDTE/DOCU_003.HTM)
- [W3resource — exercises](https://www.w3resource.com/python-exercises/python-basic-exercises.php)
- [Cywar Challenges](https://cywar.hackeru.com/challenges)
- [Cywar Fireflies](https://cywar.hackeru.com/challenges/fireflies)

## Dodatkowa dokumentacja (uzupełnienie)

- [Python official docs](https://docs.python.org/3/)
- [Python venv](https://docs.python.org/3/library/venv.html)
- [pip](https://pip.pypa.io/)
- [PyPI](https://pypi.org/)
- [Scapy](https://scapy.net/)
- [Scapy docs](https://scapy.readthedocs.io/)
- [Paramiko](https://www.paramiko.org/)
- [Paramiko docs](https://docs.paramiko.org/)
- [Kali Linux](https://www.kali.org/)
- [VirtualBox](https://www.virtualbox.org/)
- [Npcap](https://npcap.com/)
- [Wireshark](https://www.wireshark.org/)
- [OpenSSH](https://www.openssh.com/)
- [Python logging](https://docs.python.org/3/library/logging.html)
- [IANA port registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml)
- [MkDocs](https://www.mkdocs.org/)

Część historycznych odnośników może przekierowywać lub już nie działać. Adresy z nieczytelnymi separatorami odtworzono, nie potwierdzono ich dostępności online.
