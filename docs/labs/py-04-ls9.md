# PY-04-LS9 — Open Questions

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. **Do czego służy os?** Udostępnia interfejs do funkcji systemu operacyjnego, m.in. plików, katalogów, zmiennych środowiska, procesów.
2. **os.path.curdir:** wartość `'.'`, oznacza katalog bieżący, a nie pełną ścieżkę. Do pełnej ścieżki użyj os.getcwd().
3. **os.path.isdir(dir):** True, gdy ścieżka wskazuje na istniejący katalog.
4. **os.path.isfile(file):** True dla istniejącego zwykłego pliku.
5. **os.path.exists(path):** True, jeśli ścieżka istnieje (plik lub katalog); dowiązanie do brakującego celu daje False.
6. **os.path.getsize(filename):** rozmiar w bajtach; błąd OSError w razie problemu z dostępem.
7. **signal:** sygnały systemu operacyjnego informują proces asynchronicznie o zdarzeniach, mogą pochodzić od systemu lub innego procesu i wpływają na przepływ wykonywania (np. operacje I/O). Alarm pozwala procesowi otrzymać powiadomienie po czasie i ograniczyć ryzyko niekończącego się oczekiwania. `signal.alarm()` jest funkcją UNIX, nie Windows.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: File System & Error Handling](../04-files-errors/index.md)
