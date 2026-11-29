# Python dla Blue Team: automatyzacja i analiza bezpieczeństwa


Python umożliwia tworzenie elastycznych narzędzi security: zbieranie informacji, wybór istotnych danych, analizę i parsowanie logów, analizę dowodów cyfrowych, automatyzację pracy oraz integrację z SIEM. Narzędzia forensic wspierają identyfikację śladów po podejrzanej aktywności, analizę danych i formułowanie wniosków. SIEM może korzystać ze skryptów do automatyzowania przetwarzania zdarzeń. Automatyzacja ogranicza manualne operacje i zwiększa powtarzalność, ale wymaga testów, obsługi wyjątków i logowania.

Proces tworzenia narzędzia: poznaj scenariusz i wymagania, podziel cel na mniejsze elementy, zaprojektuj plan, napisz i przetestuj każdą funkcję, połącz funkcje, sprawdź wyniki, stosuj logiczne nazwy, guard main i dokumentację.

## ARP, spoofing i MiTM

ARP (Address Resolution Protocol) mapuje adres IPv4 na MAC w lokalnym segmencie. Tablica ARP zawiera poznane odwzorowania. ARP spoofing to podszywanie się pod tożsamość warstwy drugiej poprzez manipulację mapowaniami, może prowadzić do MiTM (man-in-the-middle), przechwytywania lub zakłócenia ruchu. Detektor z ćwiczenia odczytuje tablicę `arp -a`, filtruje dane i szuka duplikacji adresów MAC. Wpisy broadcast `ff-ff-ff-ff-ff-ff`/`ff:ff:ff:ff:ff:ff`, nagłówki interfejsów oraz pola niebędące mapowaniem wymagają filtracji. Log zawiera komunikat, adres MAC, datę, a rozwinięta wersja może porównywać pierwsze i ostatnie wystąpienie. 

Duplikacja nie jest jednoznacznym potwierdzeniem spoofingu; legalne konfiguracje proxy ARP, HA, wiele IP mogą mieć wspólny MAC. Uzupełnienie defensywne: potwierdź przez mapowania switcha, DHCP snooping / Dynamic ARP Inspection, PCAP, oczekiwany MAC bramy i zdarzenia zmian. Detektor to sygnał do analizy, nie automatyczna podstawa blokady. [Laboratorium ARP](../labs/py-07-ls1.md).

## Scapy i Paramiko

Scapy tworzy, analizuje i odbiera pakiety, umożliwia m.in. pracę z warstwami IP, ICMP i TCP. Paramiko to implementacja SSHv2 w Pythonie, zapewnia klienta i serwer SSH, uwierzytelnianie i transport. Projekt sieciowy wykorzystuje `IP(dst=...)`, `ICMP()`, `TCP(...)`, `RandShort()`, `sr1`, `sr`, `haslayer(TCP)`, `conf.verb` oraz `SSHClient`, `connect`, `close`, `AuthenticationException`. W przypadku braku odpowiedzi ICMP host może być nadal dostępny; brak odpowiedzi na TCP nie zawsze oznacza zamknięty port. Flagi SYN=0x02, ACK=0x10, SYN-ACK=0x12, RST=0x04. Porty 1–1023 są well-known/system ports, a zakres registered/user ports to 1024–49151 (nazwa REGISTERED_PORTS w projekcie jest myląca).

Automatyczne próby wielu haseł mogą wywołać blokady i alerty; w środowisku testowym używa się wyłącznie fikcyjnych danych i jawnej autoryzacji. Nie zapisuj prawdziwych haseł do logów i nie akceptuj automatycznie niezweryfikowanych kluczy SSH w produkcji. Zobacz [projekt końcowy](../projects/network-attacker.md).


[← Indeks wiedzy](../index.md)

## Ćwiczenia praktyczne

- [PY-07-LS1 — ARP Spoof Detector](../labs/py-07-ls1.md)
