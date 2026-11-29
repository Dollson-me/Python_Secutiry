# Programowanie, języki i interpreter


## Kod i procesor

CPU (Central Processing Unit) wykonuje instrukcje maszynowe i obliczenia. Kod maszynowy to numeryczna reprezentacja instrukcji właściwych dla architektury procesora. Program może być zapisany w pamięci jako sekwencja instrukcji; procesor pobiera, dekoduje i wykonuje instrukcje. Tranzystory działają m.in. jak elektroniczne przełączniki: stan off = 0, on = 1. Jeden bit reprezentuje dwa stany, dwa bity cztery (00, 01, 10, 11), n bitów — 2ⁿ stanów. Bit to binary digit.

Programowanie polega na opisaniu czynności, obliczeń i warunków w formie instrukcji zrozumiałych dla narzędzi wykonawczych. Kod źródłowy (source code) jest tekstową reprezentacją programu. Plain text to tekst bez formatowania wizualnego (pogrubienia, kroju, podkreślenia). Syntax to reguły zapisu: słowa kluczowe, symbole, wielkość liter, nawiasy i wcięcia. Kolejność czynności ma znaczenie tak jak w przepisie: składniki odpowiadają danym, ilości wartościom, kroki instrukcjom, kolejność przepływowi sterowania, a testowanie ocenie poprawności rezultatu. Nieprawidłowe dane i kolejność mogą zepsuć wynik.

## Python

Python to wysokopoziomowy, ogólnego przeznaczenia, dynamicznie typowany język wspierający programowanie obiektowe. Priorytetem jest czytelność; wcięcia definiują bloki. Nadaje się do automatyzacji, obliczeń, aplikacji GUI, stron i aplikacji webowych, skryptów sieciowych i narzędzi bezpieczeństwa. Jest open source, działa na Windows, Linux, UNIX i macOS; istnieją też środowiska dla Androida/iOS. Bogaty ekosystem bibliotek i frameworków oraz społeczność ułatwiają ponowne użycie kodu. Nie jest projektowany przede wszystkim jako język niskopoziomowy.

| Cecha | Python | C# | Java |
|---|---|---|---|
| Nauka | Zwykle przystępna składnia | Bardziej rozbudowana | Bardziej rozbudowana |
| Środowisko | Interpreter na wielu OS | Ekosystem .NET | JVM |
| Biblioteki/frameworki | Liczne | .NET i inne | Liczne |
| Społeczność | Duża | Duża | Duża |

Porównanie ma charakter dydaktyczny: C# nie jest ograniczony tylko do Windows, a Java ma rozbudowane biblioteki. Trudność zależy od zastosowania.

## Kompilator i interpreter

Kompilator tłumaczy kod źródłowy do reprezentacji docelowej (np. kod maszynowy, bytecode); wynik może być plikiem binarnym. Wykonanie skompilowanego programu często jest szybsze, kompilacja wymaga czasu, a binarny wynik może być zależny od platformy. Oryginalny kod źródłowy nie jest wymagany do uruchomienia samodzielnego programu natywnego, choć plik binarny można analizować. Interpreter wykonuje instrukcje w czasie działania, zwykle wymaga środowiska wykonawczego. W CPython kod jest najpierw kompilowany do bytecode, a następnie wykonywany przez maszynę wirtualną; nie jest to proste tłumaczenie pojedynczych linii na kod maszynowy. Przykłady języków tradycyjnie kompilowanych: C, C++, Swift, C#; interpretowanych: Python, PHP, JavaScript; pośrednich: Java, ActionScript, LISP. Podział nie jest ścisły: implementacje mogą łączyć kompilację i interpretację.

## Python 2 i 3

Python 2 to środowisko legacy (koniec wsparcia w 2020 r.). Biblioteki mogą być niekompatybilne z Python 3; Python 3 to domyślny wybór do nowych skryptów. Python 2 `str` to bajty, `unicode` to odrębny typ; Python 3 `str` to Unicode, a `bytes` odrębny typ. Python 2 dla `5/2` (dwa int) zwraca 2, Python 3 — 2.5. W Python 3 do dzielenia całkowitego używa się `//`. Python 2: `print "Hello"`; Python 3: `print("Hello")`.

## Implementacje

CPython — podstawowa implementacja w C i Pythonie, wykonuje bytecode. Jython — integracja z platformą Java i klasami JVM. IronPython — implementacja open source z integracją .NET. Nie każda implementacja obsługuje tę samą wersję języka i bibliotek.


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-01-LS1 — Installing Python](../labs/py-01-ls1.md)
- [PY-01-LS2 — Comments and Print](../labs/py-01-ls2.md)
- [PY-01-LS3 — PyCharm Personalization](../labs/py-01-ls3.md)
