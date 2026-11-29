# Moduły, os, sys i polecenia systemowe


Moduł to jednostka kodu (często plik `.py` lub rozszerzenie skompilowane), zawierająca definicje i instrukcje. Pakiet grupuje moduły. Import udostępnia ich funkcje, pozwala rozdzielać duże projekty i ponownie wykorzystywać kod. `import os`, `from datetime import datetime`, `import datetime as dt` to różne formy importu. `import *` utrudnia identyfikację nazw. Biblioteka standardowa jest dostarczana z Pythonem; pakiety zewnętrzne instaluje się dla wybranego interpretera. Wersja biblioteki musi być zgodna z interpreterem.

`os` udostępnia operacje systemowe. `os.system(command)` uruchamia polecenie w podpowłoce, stdout trafia do konsoli lub przekierowania, wynik to status (na UNIX kod wait, nie po prostu exit code). `os.popen(command).read()` odczytuje stdout. `>>` dopisuje stdout do pliku, `>` tworzy/zeruje plik. Przykład polecenia stałego (nie podstawiaj niesprawdzonych danych użytkownika):

```python
import os
import platform
if platform.system() == 'Windows':
    os.system('ipconfig')
    os.system('ping 8.8.8.8 >> pingTest.txt')
else:
    os.system('ifconfig')
    os.system('ping -c 4 8.8.8.8 >> pingTest.txt')
with open('pingTest.txt', 'r', encoding='utf-8', errors='replace') as file:
    print('ms' in file.read())
```

`ipconfig` służy do konfiguracji/odczytu adresacji Windows; `ifconfig` historyczne narzędzie UNIX; `ip a` współczesna alternatywa Linux. `ping` testuje odpowiedź ICMP, nie dowodzi dostępności wszystkich usług. Przekierowanie append może mieszać stare wyniki z nowymi. Przyjmując dane z input używaj `subprocess.run([...], shell=False)` zamiast sklejania poleceń — zapobiega command injection.

| Funkcja | Znaczenie |
|---|---|
| os.getcwd() | Aktualny katalog roboczy |
| os.listdir(path) | Nazwy elementów w katalogu (domyślnie CWD) |
| os.chdir(path) | Zmiana katalogu procesu |
| os.mkdir(path) | Utworzenie pojedynczego katalogu |
| os.makedirs(path) | Utworzenie z rodzicami |
| os.rmdir(path) | Usunięcie pustego katalogu |
| os.rename(src,dst) | Zmiana nazwy/przeniesienie |
| os.path.curdir | Stała `.` |
| os.path.isdir(path) | Czy istnieje katalog |
| os.path.isfile(path) | Czy istnieje zwykły plik |
| os.path.exists(path) | Czy ścieżka istnieje |
| os.path.getsize(path) | Rozmiar w bajtach |
| os.path.join(a,b) | Łączenie ścieżek z odpowiednim separatorem |
| os.walk(path) | Generator trójek: dirpath, dirnames, filenames |
| os.stat(path) | Metadane pliku/katalogu |
| sys.platform | Identyfikator platformy (win32, linux, darwin) |
| sys.exit(status) | Zgłasza SystemExit |

```python
import os
print(os.getcwd())
print(os.listdir('.'))
for dirpath, dirname, filename in os.walk('.'):
    print('Current path:', dirpath)
    print('Directories:', dirname)
    print('Files:', filename)
    break  # demonstracja pierwszego poziomu
result = os.stat('.')
print(result, result.st_mode, result.st_gid)
```

| Pole os.stat | Znaczenie |
|---|---|
| st_mode | Typ obiektu i bity uprawnień |
| st_ino | Inode UNIX, identyfikator pliku zależny od platformy |
| st_dev | Identyfikator urządzenia |
| st_nlink | Liczba dowiązań twardych |
| st_uid / st_gid | Właściciel / grupa |
| st_size | Rozmiar w bajtach |
| st_atime | Czas ostatniego dostępu |
| st_mtime | Czas ostatniej modyfikacji treści |
| st_ctime | UNIX: zmiana metadanych; nie należy zawsze utożsamiać z czasem utworzenia |

Czasy zwykle jako sekundy od epoki. `os.walk` nie podąża domyślnie za symlinkami katalogów; rekurencyjne ręczne mapowanie musi unikać cykli. Uzupełnienie: `shutil.copyfile` kopiuje treść, `shutil.copy2` próbuje zachować także metadane. `signal` obsługuje sygnały OS (np. alarm czasowy, przerwanie). Alarm jest dostępny na UNIX, może przerwać lub wpłynąć na wywołania I/O.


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
