# 00 – Megvalósíthatósági elemzés és technológiai döntések

Ez a dokumentum a NeXora projekt indulása előtti első két lépés eredményét rögzíti:
1. Megvalósíthatósági értékelés.
2. Végleges technológiai háttér és az indoklások.

Minden döntés a fejlesztés során követendő. Ha később változtatásra van szükség, itt kell dokumentálni és indokolni.

---

## 1. Megvalósíthatósági értékelés

### 1.1. Összegzés

A NeXora **megvalósítható**. A projekt mérete és komplexitása illeszkedik egy középhaladó szintű, többhetes tanulóprojekthez. Az alapverzió minden funkciója megvalósítható ingyenes, nyílt forráskódú technológiával, külső szolgáltatás nélkül, egyetlen Linux gépen (Arch Linux).

**Verdikt: ZÖLD (folytatható).** A kockázatok kezelhetők, ha az alábbi alapelveket betartjuk:
- Az első verzió legyen kisebb: a bonyolult részek (topológia következtetés, PDF riport, Scapy) később vagy egyszerűbb formában készülnek.
- A hálózati műveleteket rendszereszközökre (ping, `ip neigh`) és standard könyvtárakra építjük, nem nyers socketekre.
- A dashboard és a monitor külön folyamat, így a monitorozás a webes felülettől függetlenül működik.

### 1.2. Erősségek

| Terület | Miért kedvező |
|---|---|
| Egyetlen nyelv | A backend, a monitor, a riportok és a CLI is Python. Egységes tanulási görbe. |
| Standard könyvtár | `sqlite3`, `socket`, `ipaddress`, `subprocess`, `logging` – kevés külső függőség. |
| Kis adatmennyiség | Otthoni/irodai hálózatban néhány tíz eszköz és néhány ezer mérés naponta. SQLite bőven elég. |
| Tanulási célok lefedése | A feladatban felsorolt témák (OOP, hálózat, DB, REST, web, Git, tesztelés) mind megjelennek. |
| Portfólióérték | Működő, dokumentált, tesztelt alkalmazás, amely valós problémát old meg. |

### 1.3. Kockázatok és kezelésük

| # | Kockázat | Hatás | Valószínűség | Kezelés |
|---|---|---|---|---|
| R1 | Jogosultsági problémák (ICMP/ARP nyers socketekhez root kellhet) | Közepes | Közepes | ICMP-hez a rendszer `ping` parancsát használjuk; ARP-hez az `ip neigh` / `arp -a` kimenetét. Nyers socket (Scapy) csak opcionális, későbbi bővítés. |
| R2 | Eltérő eszközök és operációs rendszerek (Linux vs. Windows fejlesztői gép) | Közepes | Magas | Platformfüggő kódot egy külön `platform` rétegbe zárunk, és függvényeket készítünk Linuxra és Windowsra is. |
| R3 | Kezdő Git/GitHub tudás | Alacsony | Magas | Részletes `docs/14_GITHUB_GUIDE.md`, minden lépés külön magyarázattal. |
| R4 | Időhiány (heti 2–3 db 30–60 perces munkamenet) | Magas | Közepes | Kis, önálló feladatok; minden munkamenet egy elfogadási kritériummal zárul. A későbbi heti feladatok az "alapverzió" részei, a bővítések külön jelölve. |
| R5 | Topológia valótlan kapcsolatokkal | Közepes | Közepes | Kapcsolat csak akkor jelenik meg, ha megfigyelés bizonyítja (pl. ARP tábla, mint a közvetlen szomszéd). Feltételezett kapcsolat külön stílusban, jelöléssel. |
| R6 | Biztonsági/jogi visszaélés (engedély nélküli pásztázás) | Magas | Alacsony | A célhálózat konfigurációban kötelező; alapból csak a helyi alhálózat; porttartomány korlátozott; minden művelet naplózva. |
| R7 | PDF generálás bonyolósága | Alacsony | Közepes | A CSV export készül el először (7. hét eleje), a PDF utána, egyszerű táblázatos formában. |
| R8 | Adatbázis-séma későbbi módosítása | Alacsony | Közepes | Verziózott séma (`schema_version` tábla), migrációs SQL fájlok. |

### 1.4. Mi készül el az alapverzióban és mi a bővítés?

**Alapverzió (1–8. hét, kötelező):**
- Eszközfelderítés (ICMP ping sweep + ARP + hostnév).
- Ping/latency/packet loss mérés, online/offline állapot.
- DNS diagnosztika, korlátozott TCP portellenőrzés.
- SQLite tárolás, eseménynapló.
- Monitorozó folyamat időszakos futással.
- Riasztási szabályok (offline, magas latency, új eszköz, DNS hiba).
- FastAPI REST API + vanilla JS dashboard.
- Topológia nézet (ismert és feltételezett kapcsolatok megkülönböztetve).
- Napi/heti riport, CSV + PDF export.
- Pytest egység- és integrációs tesztek, dokumentáció, GitHub repó.

**Bővítés (opcionális, a 8 hét után):**
- SNMP alapú eszközinformáció.
- E-mail / webhook értesítés.
- Több alhálózat párhuzamos figyelése.
- Scapy-alapú fejlettebb felderítés.
- Történeti grafikonok hosszabb időtávra, exportálható dashboard nézet.
- Felhasználói bejelentkezés a dashboardra.

---

## 2. Végleges technológiai háttér

### 2.1. Technológiák és indoklás

| Terület | Választott technológia | Miért ezt? | Elvetett alternatíva és miért |
|---|---|---|---|
| nyelv | **Python 3.12+** | A feladat fő nyelve; gazdag standard könyvtár hálózathoz és SQLite-hoz; Arch Linuxon azonnal elérhető. | – |
| csomagkezelés | **pip + venv** | Egyszerű, mindenhol elérhető, jól tanulható. | Poetry: kevés előny egy kis projekthez, extra tanulási teher. |
| adatbázis | **SQLite, stdlib `sqlite3`** | Nincs külön szerver; egy fájl; a tanuláshoz közvetlen SQL használat a legjobb. | PostgreSQL: telepítés és üzemeltetés felesleges teher. SQLAlchemy ORM: elrejti az SQL-t, ami tanulási cél. |
| API keretrendszer | **FastAPI + Uvicorn** | Típusos validáció (Pydantic), automatikus OpenAPI dokumentáció (`/docs`), egyszerű aszinkron. | Flask: jó, de kézi validáció és dokumentáció kell hozzá. Django: túl nehéz ehhez a projekthez. |
| frontend | **HTML + CSS + vanilla JavaScript** | Nincs build eszköz, nincs npm; a böngésző natívan futtatja; a tanulási cél a web alapok. | React/Vue: build lánc és keretrendszer-tanulás elnyomná a hálózati/projektcélt. |
| topológia rajz | **Saját SVG rajzolás JavaScriptből** | Nincs külső CDN, offline is működik, teljes kontroll a megjelenítés felett. | vis.js / D3: plusz függőség; később cserélhető, ha kell. |
| grafikonok | **Chart.js (helyi, a repóba másolt fájl)** | Egyszerű, szép vonal- és oszlopdiagramok a dashboardon. | Kézi SVG diagram: több munka; matplotlib a weben: lassú és nem interaktív. |
| ICMP ping | **Rendszer `ping` parancs (`subprocess`)** | Nem kell root jogosultság; platformfüggetlenül működik; a kimenetből olvassuk a RTT-t és a packet loss-t. | Nyers ICMP socket / Scapy: root és bonyolultabb hibakezelés. |
| ARP | **Rendszer `ip neigh` (Linux) / `arp -a` (Windows)** | Az OS már karbantartja az ARP táblát; nincs nyers socket. | Scapy ARP kérés: root szükséges. |
| portellenőrzés | **`socket.connect_ex` TCP connect scan** | Standard könyvtár, nem igényel rootot, egyszerű és tanítható. | Scapy SYN scan: root, bonyolultabb. |
| DNS | **dnspython** | Saját névszerver lekérdezése, válaszidő mérése, hibakódok (NXDOMAIN, timeout) kezelése. | `socket.getaddrinfo`: nem ad válaszidőt és nem választ névszervert. |
| konfiguráció | **YAML (PyYAML)** | Olvasható, kommentálható, könnyen szerkeszthető. | JSON: nem lehet komment. INI: korlátozott szerkezet. |
| riport – CSV | **stdlib `csv`** | Egyszerű, Excelben nyitható. | – |
| riport – PDF | **reportlab** (+ **matplotlib** grafikonokhoz) | Tiszta táblázatok és beágyazott grafikonok; tiszta Python. | HTML→PDF (weasyprint): nehéz rendszerfüggőségek. |
| naplózás | **stdlib `logging`** | Szabványos, szintek (DEBUG/INFO/WARNING/ERROR), fájlba és konzolra is. | – |
| tesztelés | **pytest** + `pytest-asyncio` | A Python tesztelés de facto szabványa; egyszerű fixture-ök; a FastAPI `TestClient`-tel jól működik. | unittest: bőbeszédűbb. |
| verziókezelés | **Git + GitHub** | Tanulási cél és portfólió. | – |
| ütemezés | **Saját `asyncio` ciklus a monitor folyamatban** | Nincs extra függőség; a monitor önálló folyamatként fut. | APScheduler / Celery: felesleges bonyolultság és/vagy broker. |

### 2.2. Függőségek (tervezett `requirements.txt`)

```text
fastapi
uvicorn[standard]
pydantic
PyYAML
dnspython
reportlab
matplotlib
pytest
pytest-asyncio
httpx
```

Megjegyzés: a `httpx` a FastAPI `TestClient`-hez (integrációs tesztekhez) kell.

### 2.3. Miért NEM használunk bizonyos technológiákat?

- **Nincs Docker** az alapverzióban: egyetlen Linux gépen fut, a tanulási cél a natív környezet (venv, systemd) megértése.
- **Nincs ORM**: az SQL-t kézzel írjuk, hogy megtanuljuk az adatbázis-kezelést.
- **Nincs frontend build lánc**: nincs Node.js, nincs npm, nincs builde lépés.
- **Nincs felhőszolgáltatás**: a rendszer teljesen helyi, adat nem hagyja el a gépet.

### 2.4. Arch Linux csomagok (előzetes lista)

```bash
sudo pacman -S python python-pip git iputils iproute2 base-devel
```

- `python` – Python 3.12+
- `python-pip` – pip
- `git` – verziókezelés
- `iputils` – `ping` parancs
- `iproute2` – `ip neigh` parancs
- `base-devel` – alap fejlesztői eszközök (ha kell csomag fordításhoz)

Részletes beállítás: `docs/08_DEVELOPMENT_GUIDE.md`.

---

## 3. Döntési napló

| Dátum | Döntés | Indok |
|---|---|---|
| 2026-12-15 | FastAPI választva Flask helyett | Automatikus validáció és OpenAPI dokumentáció. |
| 2026-12-15 | Nincs ORM, kézi SQL | Adatbázis-tanulási cél. |
| 2026-12-15 | ICMP/ARP rendszereszközökkel | Root jogosultság elkerülése. |
| 2026-12-15 | Vanilla JS frontend | Nincs build lánc, az alapok tanulása a cél. |
