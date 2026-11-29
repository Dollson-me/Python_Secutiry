# PY-01-LS1 — Installing Python

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Pobierz `python-3.10.11-amd64.exe` oraz `pycharm-community-2023.1.2.exe` (wersje ćwiczeniowe). Alternatywnie użyj oficjalnych stron Python i JetBrains.
2. Uruchom instalator Python, zaznacz **Add Python to PATH**, wybierz **Install Now**, po zakończeniu **Close**. Opcjonalnie **Disable path length limit**.
3. Uruchom instalator PyCharm, zaakceptuj UAC, Welcome → Next, wybierz katalog docelowy → Next. Zaznacz skrót 64-bit i skojarzenie `.py`; Next → Install → Run PyCharm Community Edition → Finish.
4. Zaakceptuj umowę użytkownika; w Data Sharing wybierz Don't Send. Przy pierwszym uruchomieniu wybierz Do not import settings, motyw Darcula lub własny, Skip Remaining and Set Defaults.
5. New Project: nazwij projekt, wybierz Virtualenv i odpowiedni Base interpreter. Jeśli nie zostanie wykryty, użyj Browse i pokaż ukryte katalogi. Przykładowa ścieżka: `C:\Users\<user>\AppData\Local\Programs\Python\Python311\python.exe`. Dopasuj do faktycznie zainstalowanej wersji.
6. Opcja Inherit global site-packages udostępnia pakiety globalne; dla izolacji pozostaw wyłączoną, jeśli nie jest potrzebna. Utwórz projekt. PyCharm może wygenerować `main.py`. Kliknij projekt prawym przyciskiem → New → Python File → nazwa → Enter.
7. Sprawdź interpreter w konsoli. Na macOS użyj instalatora właściwego dla systemu (DMG dla PyCharm), polecenia `python3`, a nie windowsowego EXE.

## Rozwiązanie

```powershell
py --version
py -m venv .venv
.venv\Scripts\python.exe --version
```

## Wyniki, wyjaśnienia i uwagi

Windows/macOS; 15–20 min. Podręcznik pokazuje Python 3.7, instrukcja 3.10.11, notatki 3.12.1. Nie należy traktować tych numerów jako aktualnych wydań.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Introduction to Programming](../01-introduction/index.md)
