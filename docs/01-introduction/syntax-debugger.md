# Składnia, komentarze i debugger


Python jest case-sensitive: `x` i `X`, `John` i `john` są różne. Nazwa zmiennej zaczyna się literą lub `_`, dalej może zawierać cyfry; nie może być słowem kluczowym (`class`, `if`, `and`, `finally`, `return`, `raise`). `print` jest funkcją wbudowaną, nie słowem kluczowym Python 3. `=` przypisuje, `==` porównuje. Instrukcje są zwykle oddzielone nową linią. Wcięcia (indentation) określają blok funkcji, warunku, pętli lub klasy; standardowo 4 spacje. Nie mieszaj spacji i tabulatorów. Whitespace oznacza spacje, tabulatory i nowe linie.

```python
# Komentarz jednowierszowy
number = 1
number = number + 5
print("Hello World!")

def main():
    """Opis funkcji (docstring)."""
    print("Main function")
    print("Second line")
main()
```

Komentarz `#` nie jest wykonywany, dokumentuje decyzje i umożliwia czasowe wyłączenie instrukcji. Potrójne apostrofy lub cudzysłowy, np. `"""` tworzą tekst wieloliniowy; na początku modułu, klasy lub funkcji jest docstringiem dostępnym jako `__doc__`. Samodzielny literał w innym miejscu nie jest składniowo komentarzem.

## Debugger

Breakpoint zatrzymuje wykonanie **przed** zaznaczoną instrukcją. Kliknij gutter obok numeru wiersza, uruchom Debug, sprawdź Variables i Frames. Jeśli chcesz obserwować stan po instrukcji, wykonaj Step Over albo ustaw breakpoint na kolejnej linii. Prawy przycisk na breakpoint → Condition (np. `liczba == 555`) zatrzymuje tylko wybraną iterację. Suspend All/Thread określa zakres wstrzymania. View Breakpoints pokazuje wszystkie, a Mute Breakpoints tymczasowo je wyłącza.

| Akcja | Funkcja |
|---|---|
| Resume | Kontynuuj do następnego breakpointu lub zakończenia |
| Step Over | Wykonaj bieżącą instrukcję bez wejścia do wywołanej funkcji |
| Step Into | Wejdź w wywołanie funkcji |
| Step Into My Code | Wejdź tylko do kodu projektu |
| Step Out | Wykonaj resztę bieżącej funkcji i wróć do wywołującego |
| Evaluate Expression | Oceń wyrażenie w bieżącym kontekście |

Przykład: `nestedDS = ['hello', {'name': 'John', 'age': 24}, ['one', 'two']]`. Ustaw breakpoint po przypisaniu; Debug → rozwiń element w Variables → prawy przycisk → Evaluate Expression → `nestedDS[1]['name']` → wynik `John`. Call stack pokazuje aktywne wywołania funkcji, w tym rekurencyjne.


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-01-LS1 — Installing Python](../labs/py-01-ls1.md)
- [PY-01-LS2 — Comments and Print](../labs/py-01-ls2.md)
- [PY-01-LS3 — PyCharm Personalization](../labs/py-01-ls3.md)
