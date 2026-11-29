# Instalacja, CLI, PyCharm i środowiska


## Instalacja i PATH

Dystrybucje Python są dostępne jako binaria i instalatory dla różnych OS. W Windows typowa instalacja użytkownika umieszcza pliki pod `AppData\Local\Programs\Python`; opcja Add Python to PATH pozwala uruchamiać polecenie z konsoli. Instalator może oferować Disable path length limit (historyczne ograniczenie MAX_PATH 260 znaków). W ćwiczeniach występują Python 3.7.1/3.7.3/3.7.4, 3.10.11 i 3.12.1, PyCharm 2018.3.5 i 2023.1.2. Są to przykłady wersji, nie zalecenie instalowania niewspieranych wydań.

```powershell
py --version
py
python --version
```

`>>>` oznacza interaktywny prompt; wpisz `exit()` aby zakończyć. W macOS/Linux zazwyczaj użyj `python3 --version`, `python3`.

## IDE i IDLE

IDE (Integrated Development Environment) łączy edytor, narzędzia uruchamiania, analizę kodu, zarządzanie zależnościami i debugowanie. IDLE (Integrated Development and Learning Environment) to proste wieloplatformowe środowisko Pythona z dwoma oknami: Shell (instrukcje interaktywne) oraz edytor plików. Jest dostępne na Windows, UNIX i macOS. W shellu `a=10`, `b=20`, `print(a+b)` daje 30. PyCharm firmy JetBrains obsługuje projekty, interpreter, pakiety, ustawienia wyglądu i run configurations. Historyczne edycje Community i Professional różniły się zakresem narzędzi web/scientific.

## Projekt i środowisko wirtualne

Projekt grupuje pliki, konfiguracje i zależności. W PyCharm New Project → wybierz Location i Base Interpreter. Settings → Project → Python Interpreter umożliwia zmianę interpretera; Add Interpreter → Virtualenv → New/Existing. `.venv` to konwencjonalna nazwa katalogu izolowanego środowiska (nie jest to wymóg uruchomienia `.py`). Pakiety instalowane w venv nie zmieniają globalnego środowiska. Inherit global site-packages udostępnia pakiety spoza venv, ale ogranicza izolację. W razie braku interpretera wskaż ścieżkę do odpowiedniego `python.exe` lub `python3`.

Uzupełnienie praktyczne CLI:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip --version
python -m pip install scapy paramiko
python -m pip list
python -m pip freeze
```

Windows PowerShell: `py -m venv .venv`, `.\.venv\Scripts\Activate.ps1`. Można używać interpretera venv bez aktywacji. Nie commituj `.venv` do GitHuba.

## Interfejs i wykonanie

Project tree — pliki projektu i External Libraries. Editor — kod i podpowiedzi. Python Console — interaktywny interpreter. Run/Output — stdout, stderr, ścieżka uruchomienia, exit code. Terminal — powłoka OS (np. PowerShell, `whoami`); Python Packages — instalowanie pakietów do interpretera. Debug — Frames, Variables i Console. Żółte ostrzeżenia nie muszą uniemożliwiać uruchomienia; czerwony problem może wskazywać błąd składni, ale czerwona kropka w gutter często oznacza breakpoint.

Uruchamianie: zielony Play (wybrana konfiguracja), prawy przycisk → Run bieżącego pliku, Ctrl+Shift+F10, Shift+F10 (konfiguracja). W Settings → Appearance & Behavior → Appearance zmienisz motyw i font UI. Editor → Font (rozmiar, krój, odstępy), Editor → General (Ctrl + Mouse Wheel). Tab i Shift+Tab zmieniają wcięcie zaznaczenia, Ctrl+/ komentuje wiersze. Skróty mogą różnić się na macOS.

| Exit code | Typowe znaczenie |
|---:|---|
| 0 | Sukces |
| 1 | Ogólny błąd/nieobsłużony wyjątek |
| 2 | Błędne argumenty lub użycie |
| 126 | Polecenie znalezione, ale nie można go wykonać (powłoki POSIX) |
| 127 | Polecenie nieznalezione (powłoki POSIX) |
| 128 + sygnał | Konwencja powłoki dla zakończenia sygnałem |
| 255 | Zależnie od programu, np. ogólny błąd |

Kody są umowne i zależą od narzędzia. `sys.exit(1)` umożliwia ustawienie statusu.


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-01-LS1 — Installing Python](../labs/py-01-ls1.md)
- [PY-01-LS2 — Comments and Print](../labs/py-01-ls2.md)
- [PY-01-LS3 — PyCharm Personalization](../labs/py-01-ls3.md)
