# Protokoły, porty i adresacja

| Protokół | Port / identyfikator | Rola |
|---|---|---|
| FTP | TCP 21 (control), TCP 20 (active data) | Transfer plików |
| DNS | UDP/TCP 53 | Rozwiązywanie nazw |
| LDAP | TCP/UDP 389 | Usługi katalogowe |
| MySQL | TCP 3306 | Serwer bazodanowy |
| SSH | TCP 22 | Szyfrowana komunikacja zdalna |
| MS RPC | TCP 135 | Endpoint mapper |
| NetBIOS Session | TCP 139 | Sesja NetBIOS |
| SMB | TCP 445 | Usługi plików Windows |
| ICMP | IP protocol 1, nie port | Komunikaty kontrolne IPv4, echo/ping |
| ARP | EtherType 0x0806, nie port | IPv4 ↔ MAC w segmencie L2 |
| TCP | IP protocol 6 | Połączeniowy strumień |
| UDP | IP protocol 17 | Datagramy |

Porty demonstracyjne socketów: 1334, 1335, 4321, 4444, 45000, 50000. `127.0.0.1` loopback, `0.0.0.0` jako bind wszystkich interfejsów, `192.168.56.101/24` VM końcowa, `10.0.0.5`, `10.0.0.10`, `10.0.0.13`, `10.0.0.19`, `192.168.100.223` przykłady labowe; `8.8.8.8` publiczny adres DNS używany do demonstracji ping. `ff:ff:ff:ff:ff:ff` broadcast MAC. Porty 0–1023 systemowe, 1024–49151 user/registered, 49152–65535 dynamic/private. Nazwa usługi skojarzona z portem nie jest potwierdzeniem faktycznie działającego protokołu.

[← Indeks wiedzy](../index.md)
