# 04 – Követelmények (Requirements)

Ez a dokumentum a NeXora projekt minden követelményét rögzíti. Minden követelménynek van egyedi azonosítója, így a tervekben, feladatokban és tesztekben hivatkozni lehet rá.

Azonosítók:
- **FR-xx** – funkcionális követelmény
- **NFR-xx** – nem funkcionális követelmény
- **SR-xx** – rendszerkövetelmény
- **TR-xx** – technikai követelmény
- **SEC-xx** – biztonsági követelmény

---

## 1. Funkcionális követelmények

### 1.1. Eszközfelderítés (FR-01 – FR-05)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-01 | A rendszer a konfigurációban megadott alhálózat(ok) tartományában felderíti az elérhető eszközöket. | Kötelező | Egy konfigurált /24-es tartományban legalább a pingre válaszoló eszközök megjelennek az adatbázisban. |
| FR-02 | A rendszer eszközönként IP-címet, MAC-címet (ahol technikailag lehetséges) és hostnevet gyűjt. | Kötelező | Az eszköz rekordja tartalmazza az IP-t; a MAC és hostnév mező kitöltött vagy `NULL`/`ismeretlen` jelöléssel. |
| FR-03 | A rendszer megkülönbözteti a ténylegesen felderített adatot az ismeretlen/feltételezett adattól. | Kötelező | A felület és az API jelzi, ha egy adat (`mac`, `hostname`, `device_type`) ismeretlen vagy becsült. |
| FR-04 | A rendszer felismeri az újonnan megjelenő eszközöket. | Kötelező | Új MAC/IP esetén `new_device` esemény és riasztás keletkezik. |
| FR-05 | A rendszer jelzi a korábban ismert, de eltűnt eszközöket. | Kötelező | Egy korábban ismert eszköz elérhetetlenné válása után `offline` állapot és riasztás keletkezik. |

### 1.2. Elérhetőség ellenőrzése (FR-06 – FR-10)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-06 | Ping alapú elérhetőség ellenőrzés. | Kötelező | Egy elérhető és egy elérhetetlen tesztcél helyes online/offline eredményt ad. |
| FR-07 | Válaszidő (RTT) mérése. | Kötelező | A mért érték ms-ban kerül tárolásra; több minta esetén min/avg/max számolható. |
| FR-08 | Packet loss vizsgálata. | Kötelező | A mérés rögzíti az elküldött/fogadott csomagok számát és a veszteség %-át. |
| FR-09 | Online/offline állapot meghatározása és tárolása. | Kötelező | Az eszköz aktuális állapota lekérdezhető az API-ból és megjelenik a dashboardon. |
| FR-10 | Az elérhetetlenség időpontjának naplózása és válaszidő-statisztikák. | Kötelező | Állapotváltozás ± időpont bekerül az eseménynaplóba; átlagos RTT lekérdezhető időablakra. |

### 1.3. Portellenőrzés (FR-11 – FR-13)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-11 | Kiválasztott eszközök portjainak ellenőrzése korlátozott tartományban (pl. 1–1024 vagy konfigurált lista). | Kötelező | A vizsgált portok száma soha nem lépi túl a konfigurált maximumot. |
| FR-12 | Nyitott portok felismerése és ismert szolgáltatásnév hozzárendelése (pl. 22→SSH, 80→HTTP, 443→HTTPS). | Kötelező | Ismert port esetén a szolgáltatásnév megjelenik az eredményben. |
| FR-13 | Az ellenőrzési eredmények tárolása. | Kötelező | A `port_checks` tábla tartalmazza eszköz, port, protokoll, állapot, időpont adatokat. |

### 1.4. DNS-diagnosztika (FR-14 – FR-17)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-14 | Domainnevek IP-címének lekérdezése. | Kötelező | Egy érvényes domain (pl. example.com) esetén IP-cím jelenik meg. |
| FR-15 | DNS-feloldás ellenőrzése és válaszidő mérése. | Kötelező | A válaszidő ms-ban tárolódik; sikeres/sikertelen jelző rögzítve. |
| FR-16 | DNS-szerver elérhetőségének vizsgálata. | Kötelező | Konfigurált névszerver elérhetősége ellenőrizhető. |
| FR-17 | Sikertelen DNS-lekérdezések felismerése és naplózása. | Kötelező | Nem létező domain esetén `dns_error` esemény és riasztás keletkezik. |

### 1.5. Monitorozás (FR-18 – FR-21)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-18 | Eszközök folyamatos (időszakos) állapotellenőrzése konfigurálható intervallummal. | Kötelező | A monitor a beállított időközönként új méréseket ment. |
| FR-19 | Válaszidők változásának követése időben. | Kötelező | Egy eszköz mérései időrendben visszakérdezhetők. |
| FR-20 | Hálózati kimaradások felismerése (adott időnél hosszabb offline állapot). | Kötelező | Hosszú offline esetén `long_outage` riasztás jön létre. |
| FR-21 | Korábbi mérések összehasonlítása (időszakok szerinti statisztika). | Ajánlott | Két időablak átlag RTT-je összevethető az API-ban. |

### 1.6. Topológia (FR-22 – FR-23)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-22 | Grafikus topológiai nézet: router, switch, kliens, szerver, egyéb eszköz kategóriák. | Kötelező | A dashboardon megjelenik a rajz az eszközökkel és kategória-jelöléssel. |
| FR-23 | A ténylegesen ismert kapcsolat és a feltételezett kapcsolat megkülönböztetése; IP alapú hamis kapcsolat tilos. | Kötelező | Bizonyított kapcsolat folytonos, feltételezett szaggatott vonallal és magyarázattal jelenik meg; IP-cím hasonlóság önmagában nem hoz létre kapcsolatot. |

### 1.7. Riasztások (FR-24 – FR-27)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-24 | Eszköz offline állapotának jelzése. | Kötelező | Offline esetén riasztás létrejön a küszöbérték szerint. |
| FR-25 | Szokatlanul magas válaszidő jelzése. | Kötelező | RTT > konfigurált küszöb esetén riasztás. |
| FR-26 | Ismeretlen eszköz megjelenésének jelzése. | Kötelező | Új eszköz esetén riasztás `new_device` típussal. |
| FR-27 | DNS-hibák és hosszabb kimaradások jelzése; a küszöbértékek és szabályok módosíthatók. | Kötelező | A szabályok módosítása az API-n/configon keresztül érvényesül, és a riasztás a módosított értékhez igazodik. |

### 1.8. Webes felület (FR-28 – FR-31)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-28 | Dashboard: aktív és offline eszközök száma. | Kötelező | A számok egyeznek az adatbázis aktuális állapotával. |
| FR-29 | Felismert eszközök listája: IP, MAC, hostnév, állapot, ping/latency adatok. | Kötelező | A lista böngészőben megjelenik, adat az API-ból jön. |
| FR-30 | Riasztások, hálózati statisztikák és topológia megjelenítése. | Kötelező | Mindhárom szekció elérhető a dashboardon. |
| FR-31 | A felület átlátható és reszponzív (asztali és kisebb kijelzőn is használható). | Kötelező | 360 px és 1400 px szélesség között használható marad. |

### 1.9. Adatbázis és riportok (FR-32 – FR-35)

| ID | Követelmény | Prioritás | Elfogadási kritérium |
|---|---|---|---|
| FR-32 | Az eszközök, mérések, válaszidők, állapotváltozások, riasztások és eseménynapló tárolása SQLite-ban. | Kötelező | Minden felsorolt adattípusnak megfelelő táblája van (`docs/06_DATABASE.md`). |
| FR-33 | Korábbi adatok visszakereshetők. | Kötelező | API szűrők: időablak, eszköz, típus. |
| FR-34 | Napi és heti riportok készítése (eszközállapot, kimaradások, átlagos válaszidő, riasztások összesítője). | Kötelező | Riport kérhető API-ból / parancssorból; tartalmazza az összes felsorolt adatot. |
| FR-35 | CSV és PDF exportálás. | Kötelező | Mindkét formátum letölthető, és megnyitható (Excel/böngésző). |

---

## 2. Nem funkcionális követelmények

| ID | Követelmény | Mérés / ellenőrzés |
|---|---|---|
| NFR-01 | Moduláris felépítés: modulok egy felelősségi körrel, laza csatolással. | Kódátvizsgálat; egy modul importja nem függ a webtől. |
| NFR-02 | Olvasható, dokumentált, típusjelöléssel ellátott kód, következetes névhasználat. | Ruff/pep8 szemlélet, docstringek a publikus függvényeken. |
| NFR-03 | Ellenálló hibakezelés: hálózati hiba vagy rossz bemenet nem állítja le a folyamatot. | Hibás bemeneti tesztek (`07_TEST_PLAN.md`). |
| NFR-04 | Reszponzív felület. | Manuális ellenőrzés 360 px és 1400 px szélességen. |
| NFR-05 | Teljesítmény: egy ping ellenőrzés ≤ 2 s; dashboard API válasz < 300 ms (kis adatbázison). | Egyszerű időmérés. |
| NFR-06 | Alacsony erőforrás-igény: monitor folyamat < 100 MB memória tipikus terheléssel. | `ps`/`htop` ellenőrzés. |
| NFR-07 | Tesztelhetőség: az üzleti logika hálózat nélkül is tesztelhető (injektált/mock adatforrások). | Unit tesztek mock pinggel/DNS-sel. |
| NFR-08 | A rendszer konfigurációval testre szabható külső kódmódosítás nélkül. | `config/config.yaml` módosításával változik a viselkedés. |
| NFR-09 | Ingyenes, nyílt forráskódú technológiák, külső szolgáltatás nélkül. | `docs/00_FEASIBILITY_AND_TECH_STACK.md` |
| NFR-10 | Hordozhatóság: Linux az elsődleges, Windows fejlesztői gépen is futtatható. | Platformfüggő kód elkülönítve, fallback kezelés. |

---

## 3. Rendszerkövetelmények

| ID | Követelmény |
|---|---|
| SR-01 | Operációs rendszer: Arch Linux (elsődleges), más Linux disztribúció támogatott; Windows fejlesztéshez. |
| SR-02 | Python 3.12 vagy újabb. |
| SR-03 | Legalább 1 GB szabad lemezterület (venv + adatbázis + riportok). |
| SR-04 | Hálózati kapcsolat a vizsgált LAN-hoz; megfelelő jogosultság a `ping` futtatásához. |
| SR-05 | Böngésző a dashboardhoz (modern Chrome/Firefox). |
| SR-06 | Szükséges rendszereszközök: `iputils` (ping), opcionálisan `iproute2` (ip neigh). |
| SR-07 | Az SQLite adatbázis és a konfiguráció a projektmappában lévő `data/` és `config/` alatt található. |

---

## 4. Technikai követelmények

| ID | Követelmény |
|---|---|
| TR-01 | Nyelv: Python 3.12+, típusjelölések használata. |
| TR-02 | Backend: FastAPI + Uvicorn, REST API JSON formátumban. |
| TR-03 | Adatbázis: SQLite, kézi SQL, `schema_version` alapú migráció. |
| TR-04 | Frontend: HTML5, CSS3, vanilla JavaScript; a statikus fájlok a `src/nexora/web/static/` alatt. |
| TR-05 | Konfiguráció: YAML (`config/config.yaml`), példa: `config/config.example.yaml`. |
| TR-06 | Naplózás: Python `logging`, fájlba (`logs/nexora.log`) és konzolra is. |
| TR-07 | Tesztelés: pytest, unit és integrációs tesztek, külső hívások mockolva. |
| TR-08 | Hálózati műveletek: `subprocess` (ping, ip neigh), `socket` (port), `dnspython` (DNS). |
| TR-09 | Riportok: `csv` (stdlib), `reportlab` (PDF), `matplotlib` (grafikonok). |
| TR-10 | Kódszervezés: `src/nexora/` csomag, modulonkénti alcsomagok. |
| TR-11 | A repóban nincs érzékeny adat, adatbázis, napló, generált riport. |

---

## 5. Biztonsági követelmények

| ID | Követelmény | Ellenőrzés |
|---|---|---|
| SEC-01 | Csak saját vagy kifejezetten engedélyezett hálózaton használható. A felület/readme figyelmeztet. | Dokumentáció ellenőrzése. |
| SEC-02 | A vizsgált hálózati tartomány(ok) explicit módon konfigurálhatók. | `config.yaml` `network.allowed_cidrs` mező. |
| SEC-03 | Nincs automatikus, korlátlan hálózati pásztázás. Alapértelmezés: csak a helyi alhálózat, méretkorlát (pl. max /24, max 254 cím). | Konfiguráció és kódellenőrzés; teszt rossz tartományra. |
| SEC-04 | Portellenőrzés csak korlátozott porttartományon és engedélyezett célokon. Max. portszám / timeout konfigurálható. | Konfiguráció + teszt. |
| SEC-05 | Minden hálózati művelet naplózva (cél, művelet, időpont, eredmény). | Log fájl ellenőrzése. |
| SEC-06 | Ne tároljunk szükségtelen érzékeny adatot (pl. jelszó, payload). | Adatbázis séma ellenőrzése. |
| SEC-07 | Biztonságos alapértelmezések: a web szerver `127.0.0.1`-re köt alapból, csak konfigurálhatóan nyílik meg a LAN felé. | `config.example.yaml` és kódellenőrzés. |
| SEC-08 | Jelszavak, API-kulcsok, `.env`, valódi konfiguráció nem kerül a repóba (`.gitignore`). | `git status` ellenőrzés; `.gitignore` átvizsgálása. |
| SEC-09 | A riportok és naplók nem tartalmaznak érzékeny adatot, és nem kerülnek a repóba. | `.gitignore` + ellenőrzés. |
| SEC-10 | A hálózati bemenetek validálása (IP, CIDR, domain, portszám) hibás bemenet esetén hibát ad, nem indít műveletet. | Hibás bemeneti tesztek. |
