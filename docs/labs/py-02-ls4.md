# PY-02-LS4 — Dictionary Lab

**Przewidywany czas:** 15-20 min.

## Zadanie i instrukcja wykonania

1. Utwórz `ProtocolsDict` z FTP:21, DNS:53, LDAP:389, MySQL:3306.
2. Pobierz nazwę usługi do `question`.
3. Sprawdź `question in ProtocolsDict.keys()`.
4. Odczytaj wartość klucza do `answer`, wypisz protokół i port.
5. Jeśli klucz nie istnieje, wypisz komunikat.

## Rozwiązanie

```python
ProtocolsDict = {"FTP": 21, "DNS": 53, "LDAP": 389, "MySQL": 3306}
question = input("For which protocol would you like to know the port number? ")
if question in ProtocolsDict.keys():
    answer = ProtocolsDict[question]
    print("The port number for protocol " + question + " is " + str(answer) + "!")
else:
    print("Protocol cannot be found.")
```

## Wyniki, wyjaśnienia i uwagi

FTP → 21; DNS → 53; HTTP → brak. Klucze są case-sensitive. Numer portu to konwencja, nie dowód rozpoznania usługi.

[← Wszystkie laboratoria](index.md)

[Powiązana teoria: Data Types & Conditions](../02-data-types-conditions/index.md)

## Kod do pobrania / uruchomienia

- [`solution.py`](../examples/py-02-ls4/solution.py)
