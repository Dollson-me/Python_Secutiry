# For, while, range, len i sterowanie pętlą


Pętla powtarza blok instrukcji. `for` iteruje po obiekcie iterowalnym (np. str, list, tuple, dict, range), czyli dokonuje traversal; nie musi znać liczby elementów z góry. W odróżnieniu od klasycznej pętli C z inicjalizacją, warunkiem i zmianą licznika, Python pobiera kolejne elementy iteratora. `while` sprawdza warunek przed każdą iteracją, może wykonać zero iteracji. `while True` działa aż `break`, wyjątek lub zakończenie procesu.

```python
names = ['Dave','John','Ben','Jud','Baby']
for name in names:
    print(name)
    if name == 'Ben':
        break
else:
    print('All names were printed!')
```

`else` pętli wykona się przy normalnym wyczerpaniu iteratora lub fałszywym warunku while, ale nie po `break`. `range(stop)` zaczyna od 0, `range(start, stop, step)` ma wyłączny stop i niezerowy krok; `range(1,10,2)` → 1,3,5,7,9. `len(obj)` zwraca liczbę elementów. `range(len(lista))` iteruje indeksy; `enumerate(lista)` jest uzupełnieniem przydatnym gdy potrzeba indeksu i wartości. Można iterować po części listy `colors[1:4]`.

```python
for char in 'jestem studentem':
    print(char)
for i in range(5):
    print(i)
counter = 0
while counter < 10:
    counter += 1
    if counter == 7:
        print('The counter reached the max number:', counter)
        break
    print('The current number is:', counter)
```

| Instrukcja | Działanie |
|---|---|
| break | Natychmiast opuszcza najbliższą pętlę |
| continue | Pomija resztę aktualnej iteracji i przechodzi do następnej |
| pass | Nic nie robi, tylko wypełnia wymagany blok składniowy |

```python
for counter in range(1, 10):
    if counter == 7:
        continue
    print(counter)
for counter in range(1, 10):
    if counter == 7:
        pass
    print(counter)
```

Pierwszy przykład nie wypisze 7; drugi wypisze wszystkie liczby. Pętla nieskończona musi mieć świadomie zaprojektowaną drogę wyjścia (np. użytkownik wpisuje 0/exit), inaczej może zużyć zasoby lub się zawiesić. `counter += 1` i `counter = counter + 1` dają w przypadku int ten sam efekt. Warunki wewnątrz pętli służą filtrowaniu wyników.

## Zagnieżdżanie

```python
numlist = []
for i in range(5):
    numlist.append([])
    for b in range(5):
        numlist[i].append(b)
print(numlist)
```

Wynikiem jest pięć odrębnych list po pięć liczb 0–4; wewnętrzna pętla wykonuje się w całości dla każdej iteracji zewnętrznej. Unikaj `[[0]*5]*5`, jeśli wiersze mają być niezależne (powielone referencje).


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-03-LS1 — Range Loop](../labs/py-03-ls1.md)
- [PY-03-LS2 — Loops in Nested Lists](../labs/py-03-ls2.md)
- [PY-03-LS3 — Loops and Conditions](../labs/py-03-ls3.md)
- [PY-03-LS4 — User Dictionary](../labs/py-03-ls4.md)
- [PY-03-LS5 — While and Conditions](../labs/py-03-ls5.md)
