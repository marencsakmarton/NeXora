# 01 – Projekt Charter (Project Charter)

## 1. Projekt neve

**NeXora – Network Monitoring and Diagnostics System**

## 2. Projekt célja

Egy Python-alapú hálózatfelügyeleti és diagnosztikai alkalmazás elkészítése, amely egy konfigurálható, engedélyezett helyi hálózaton:

- felismeri az elérhető eszközöket (IP, MAC, hostnév),
- méri az elérhetőséget és a hálózati teljesítményt (ping, latency, packet loss),
- diagnosztizál (DNS, korlátozott portellenőrzés),
- folyamatosan monitoroz és tárolja az eredményeket,
- rendellenességeknél riasztást ad,
- webes dashboardon és topológiai nézetben megjeleníti az állapotot,
- napi és heti riportokat készít (CSV, PDF).

A projekt másodlagos célja a fejlesztő tanulása: Python OOP, hálózati programozás, SQL/SQLite, REST API, webfejlesztés, Linux, Git/GitHub, tesztelés. A végeredmény egy GitHubon bemutatható portfólióprojekt.

## 3. Problémafelvetés

Egy kis otthoni vagy irodai hálózatban nehéz átlátni:
- milyen eszközök vannak a hálózaton,
- melyik eszköz elérhető és melyik nem,
- mikor és miért volt kimaradás,
- lassult-e a hálózat vagy a DNS,
- megjelent-e egy ismeretlen eszköz.

A meglévő megoldások (pl. Zabbix, PRTG) erős eszközök, de nagyok, bonyolultak és gyakran fizetősek. Egy kis hálózathoz könnyű, helyben futó, tanulható és testreszabható eszköz kell.

## 4. Elérendő eredmények

| # | Eredmény | Mérhető forma |
|---|---|---|
| E1 | Működő CLI diagnosztika | Ping, DNS és portellenőrzés futtatható a konzolból. |
| E2 | Működő eszközfelderítés | A konfigurált alhálózat eszközei IP/MAC/hostnév adatokkal megjelennek. |
| E3 | Folyamatos monitorozás | A monitor folyamat időszakos méréseket ment az SQLite adatbázisba. |
| E4 | Riasztási rendszer | Offline, magas latency, új eszköz és DNS hiba esetén riasztás jön létre. |
| E5 | Webes dashboard | Aktív/offline eszközök, lista, riasztások, statisztikák, topológia böngészőből elérhető. |
| E6 | Riportok | Napi/heti riport CSV és PDF formában exportálható. |
| E7 | Tesztek | Automatizált pytest tesztek zöldek. |
| E8 | Dokumentáció és repó | Teljes dokumentációs csomag és tiszta GitHub repó. |

## 5. Projekt hatóköre

### 5.1. Benne van (In scope)

- Helyi (LAN) hálózat eszközfelderítése explicit módon megadott tartományon.
- Ping alapú elérhetőség, válaszidő és packet loss mérés.
- DNS diagnosztika, korlátozott TCP portellenőrzés.
- SQLite adatbázis és eseménynapló.
- Monitorozó folyamat, riasztási szabályok küszöbértékekkel.
- FastAPI REST API és reszponzív webes dashboard.
- Topológiai nézet (ismert és feltételezett kapcsolatok megkülönböztetése).
- Napi/heti riport, CSV és PDF export.
- Pytest tesztek, Arch Linux fejlesztői környezet, Git/GitHub.

### 5.2. Nincs benne (Out of scope, alapverzió)

- Engedély nélküli vagy automatikus, korlátlan hálózati pásztázás.
- Saját hálózatomon kívüli vagy nem engedélyezett eszközök vizsgálata.
- SNMP-alapú eszközlekérdezés (későbbi bővítés).
- E-mail/SMS/webhook értesítés (későbbi bővítés).
- Felhasználói bejelentkezés, jogosultságkezelés.
- Felhőalapú tárolás, több eszközön szinkronizálás.
- Mobilos natív alkalmazás.

## 6. Funkcionális követelmények (összefoglaló)

A részletes lista: `docs/04_REQUIREMENTS.md`.

| Azonosító | Követelmény |
|---|---|
| FR-01 | A rendszer a konfigurációban megadott hálózati tartomány(ok) eszközeit felderíti. |
| FR-02 | Az eszközökről IP-t, MAC-et (ha lehet) és hostnevet tárol. |
| FR-03 | Az új és az eltűnt eszközöket felismeri és jelzi. |
| FR-04 | Ping alapú ellenőrzést végez: online/offline, RTT, packet loss. |
| FR-05 | A kiválasztott eszközökön korlátozott portellenőrzést végez. |
| FR-06 | DNS-lekérdezéseket és válaszidőket mér, hibát naplóz. |
| FR-07 | Időszakos monitorozást végez és az adatokat tárolja. |
| FR-08 | Riasztásokat készít módosítható küszöbértékek alapján. |
| FR-09 | Webes dashboardon megjeleníti az állapotot, listákat, statisztikákat. |
| FR-10 | Topológiai nézetet rajzol az ismert és feltételezett kapcsolatokkal. |
| FR-11 | Napi és heti riportokat készít, CSV és PDF exporttal. |
| FR-12 | Korábbi mérések visszakereshetők az adatbázisból / API-ból. |

## 7. Nem funkcionális követelmények (összegzés)

| Azonosító | Követelmény |
|---|---|
| NFR-01 | Moduláris felépítés, egymástól elkülönített felelősségi körök. |
| NFR-02 | A kód olvasható, dokumentált, típusjelölésekkel ellátott. |
| NFR-03 | Hibakezelés: hálózati hibák nem állítják le a programot. |
| NFR-04 | Reszponzív, könnyen használható webes felület. |
| NFR-05 | Egy tipikus mérés 1–2 másodpercen belül lefut; a dashboard gyorsan betölt. |
| NFR-06 | A rendszer kis erőforrás-igényű (CPU, memória) otthoni gépen. |
| NFR-07 | Tesztelhetőség: az üzleti logika hálózat nélkül is tesztelhető. |
| NFR-08 | Biztonságos alapbeállítások (lásd 12. pont és `04_REQUIREMENTS.md`). |

## 8. Korlátok

- **Idő:** heti 2–3 db 30–60 perces munkamenet (iskolai lyukasórák), összesen 8 hét.
- **Eszköz:** fejlesztés Linuxon (Arch Linux) történik; a fejlesztői gépen is elérhető Windows, ezért a platformfüggő részeket kezelni kell.
- **Jogosultság:** a fejlesztő nem rendszergazda a hálózaton; a rendszer nem igényel root jogot az alapfunkciókhoz.
- **Hálózat:** csak saját vagy engedélyezett hálózat tesztelhető.
- **Erőforrás:** nincs fizetős szolgáltatás, nincs külső szerver.
- **Tudásszint:** középhaladó Python; a dokumentáció tanulási segédletet is ad.

## 9. Feltételezések

- A fejlesztői gép Arch Linuxot futtat (esetleg virtuális gépen), és van Python 3.12+.
- A tesztelés otthoni vagy iskolai laborhálózatban történik, ahol a pásztázás engedélyezett.
- Az SQLite fájl egyetlen gépről, egyetlen monitor folyamatból íródik (nincs többírásos verseny).
- A webes dashboard ugyanazon a gépen fut, helyi hálózatról elérhető (opcionálisan a böngészőből).
- A riportok generálása a monitorral azonos gépen történik.

## 10. Sikerkritériumok

A projekt akkor sikeres, ha mind a következők teljesülnek:

1. Az alkalmazás a `docs/08_DEVELOPMENT_GUIDE.md` szerint telepítve elindul Arch Linuxon.
2. A felderítés megtalálja a tesztlab hálózat eszközeit, és az adatbázisba menti őket.
3. A monitor folyamatosan mér, és az adatok visszakereshetők.
4. Legalább 4 riasztási szabály működik és tesztelt.
5. A dashboard böngészőből elérhető, reszponzív, megjeleníti az eszközöket, statisztikákat, riasztásokat és a topológiát.
6. Napi és heti riport CSV és PDF formátumban letölthető.
7. A pytest tesztek zöldek (cél: a teszttervben felsorolt tesztesetek legalább 80%-a automatizált és sikeres).
8. A GitHub repó tartalmazza a teljes dokumentációt és a forráskódot, titkok és adatbázis nélkül.
9. A README alapján egy külső fejlesztő képes telepíteni és elindítani az alkalmazást.

## 11. Érintettek és szerepek

| Szerep | Felelősség |
|---|---|
| Fejlesztő (a projektgazda) | Tanulás, kódolás, döntések, Git használat. |
| Mentor / projektvezető (az oktatói szerep) | Tervek, útmutatás, ellenőrzés, haladáskövetés. |
| Jövőbeli felhasználó | Otthoni/irodai rendszergazda, aki a dashboardot használja. |

## 12. Biztonsági alapelvek (charter szinten)

- Csak saját vagy engedélyezett hálózat.
- Explicit konfigurált célhálózat, alapból a helyi alhálózat.
- Nincs automatikus, korlátlan pásztázás.
- Korlátozott portellenőrzés.
- Minden hálózati művelet naplózása.
- Titkok, adatbázis, naplók, riportok nem kerülnek a Git repóba.
- Személyes konfiguráció helyett `config.example.yaml`.
