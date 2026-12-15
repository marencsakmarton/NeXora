# 07 – Tesztterv (Test Plan)

## 1. Tesztelési stratégia

A NeXora tesztelése három szinten történik:

| Szint | Mi történik | Eszköz | Mikor fut |
|---|---|---|---|
| **Egységteszt (unit)** | Egy modul/függvény viselkedése izoláltan, hálózat és valódi adatbázis nélkül (mockolt külső hívások, memória SQLite). | pytest, unittest.mock | Minden commit előtt / gyakran |
| **Integrációs teszt** | Több modul együtt: API + DB, monitor ciklus + DB, riport + DB. Memória vagy ideiglenes SQLite fájl. | pytest, FastAPI TestClient, tmp_path | Heti munkamenet végén, commit előtt |
| **Manuális teszt** | Valódi hálózat, böngésző, CLI, riport megnyitás. A tesztlab forgatókönyvei szerint. | Kézi, `docs/11_NETWORK_TESTING.md` | Funkció elkészültekor és a 8. héten |

Alapelvek:
- A tesztek **determinisztikusak**: nem függnek internettől vagy a valódi hálózattól (kivéve a külön jelölt manuális forgatókönyvek).
- A külső hívásokat (`subprocess.run`, `socket`, `dns.resolver`) **mockoljuk** (`unittest.mock.patch` / `monkeypatch`).
- Minden teszt a `tests/` mappában van, a fájlnevek `test_*.py`.
- Futtatás: `pytest -q` a projekt gyökeréből, aktív venv-ben.
- Cél a 8. hét végére: **≥ 25–35 zöld teszt**, 0 failing, a kritikus modulok lefedve.

## 2. Tesztkörnyezet

- Python 3.12+, pytest, pytest-asyncio, httpx (TestClient).
- `tests/conftest.py` fixture-ök:
  - `test_config`: alapértelmezett teszt konfiguráció (memóriában, nem fájlból).
  - `db_conn`: memória SQLite kapcsolat a sémával (`:memory:`, `PRAGMA foreign_keys = ON`).
  - `sample_devices`: néhány minta eszköz a DB-ben (router, kliens, szerver).
  - `client`: FastAPI `TestClient` teszt DB-vel.
- A tesztek **soha nem írnak** a `data/nexora.db` fájlba.
- A `tests/fixtures/` mappában minta kimenetek: `ping_linux_ok.txt`, `ping_linux_loss.txt`, `ping_win_ok.txt`, `ip_neigh.txt`, `arp_win.txt`.

## 3. Egységtesztek (tervezett)

### 3.1. Ping (`test_ping.py`)

| ID | Teszteset | Bemenet | Elvárt eredmény |
|---|---|---|---|
| UT-P01 | Sikeres ping kimenet feldolgozása (Linux) | mockolt `ping` kimenet, 4/4 válasz, avg 12.5 ms | `success=True`, `sent=4`, `received=4`, `packet_loss_pct=0`, `rtt_avg_ms≈12.5` |
| UT-P02 | Részleges csomagvesztés | mockolt kimenet, 3/4 válasz, 25% loss | `received=3`, `packet_loss_pct=25`, `status="online"` |
| UT-P03 | Teljes csomagvesztés | mockolt kimenet, 0 válasz, 100% loss | `success=False`, `packet_loss_pct=100`, `status="offline"` |
| UT-P04 | Timeout / kivétel | `subprocess.TimeoutExpired` | nem dob kezeletlen kivételt; `success=False`, `status="offline"`, `error` kitöltött |
| UT-P05 | Windows formátum | mockolt Windows ping kimenet | helyes parse (RTT és loss) |
| UT-P06 | Érvénytelen cél | `ping_host("nem-ip")` | hibás bemenet → hibaüzenet / `success=False`, nem hív subprocess-t |

### 3.2. DNS (`test_dns.py`)

| ID | Teszteset | Bemenet | Elvárt eredmény |
|---|---|---|---|
| UT-D01 | Sikeres feloldás | mock resolver → `["93.184.216.34"]` | `success=True`, IP lista helyes, `response_time_ms >= 0` |
| UT-D02 | NXDOMAIN | mock `NXDOMAIN` kivétel | `success=False`, `error_code="NXDOMAIN"` |
| UT-D03 | Timeout | mock `LifetimeTimeout` | `success=False`, `error_code="TIMEOUT"` |
| UT-D04 | Üres domain | `""` | validációs hiba, nem indít lekérdezést |
| UT-D05 | Egyéni szerver | `server="192.168.1.1"` | a resolver erre a szerverre van beállítva |

### 3.3. Portok (`test_ports.py`)

| ID | Teszteset | Bemenet | Elvárt eredmény |
|---|---|---|---|
| UT-O01 | Nyitott port | mock `connect_ex` → 0 | `state="open"` |
| UT-O02 | Zárt port | mock `connect_ex` → 111 | `state="closed"` |
| UT-O03 | Szolgáltatásnév | port 22, 80, 443 | `service` = ssh, http, https |
| UT-O04 | Portszám-korlát | kérés `1-65535`, `max_ports=64` | legfeljebb 64 port vizsgálva |
| UT-O05 | Nem engedélyezett cél | cél nincs az `allowed_targets`-ban | `PermissionError` / megtagadott művelet |
| UT-O06 | Hibás porttartomány | `"abc"`, `"0-70000"` | validációs hiba |

### 3.4. Hálózat / CIDR (`test_network.py`)

| ID | Teszteset | Bemenet | Elvárt eredmény |
|---|---|---|---|
| UT-N01 | Érvényes privát CIDR | `192.168.1.0/24` | elfogadva, 254 cím |
| UT-N02 | Publikus CIDR | `8.8.8.0/24`, `allow_public=false` | elutasítva |
| UT-N03 | Túl nagy tartomány | `10.0.0.0/8` | elutasítva (méretkorlát) |
| UT-N04 | Hibás CIDR | `192.168.1.0/33` | validációs hiba |
| UT-N05 | Üres lista, local_only | nincs megadva tartomány | a helyi alhálózat használata vagy érthető hiba |

### 3.5. Tárolás (`test_storage_devices.py`, `test_storage_measurements.py`)

| ID | Teszteset | Elvárt eredmény |
|---|---|---|
| UT-S01 | Eszköz beszúrása | rekord lekérdezhető IP alapján |
| UT-S02 | Upsert meglévő IP-re | nem duplikál, `last_seen` frissül, adat megmarad |
| UT-S03 | Mérés mentése és lekérdezése | időrendben visszaadja |
| UT-S04 | Átlagos RTT számítás | helyes átlag az időablakban |
| UT-S05 | Idegen kulcs érvényesítés | nem létező `device_id` → hiba |
| UT-S06 | Paraméterezett lekérdezés | SQL injection karakterek (`' OR 1=1--`) nem adnak vissza mindent |

### 3.6. Riasztási szabályok (`test_alert_rules.py`)

| ID | Teszteset | Bemenet | Elvárt eredmény |
|---|---|---|---|
| UT-A01 | Offline riasztás | 2 egymás utáni sikertelen mérés | `offline` riasztás létrejön |
| UT-A02 | Nincs offline riasztás | 1 sikertelen mérés (küszöb 2) | nincs riasztás |
| UT-A03 | Magas latency | RTT 200 ms, küszöb 150 | `high_latency` riasztás |
| UT-A04 | Latency a küszöb alatt | RTT 100 ms | nincs riasztás |
| UT-A05 | Duplikáció megelőzése | két ciklus ugyanazzal a feltétellel | csak 1 aktív riasztás |
| UT-A06 | Új eszköz | nem ismert MAC/IP | `new_device` riasztás |
| UT-A07 | Riasztás megoldása | feltétel elmúlik | `status="resolved"`, `resolved_at` kitöltve |
| UT-A08 | DNS hiba | sikertelen DNS mérés | `dns_error` riasztás |
| UT-A09 | Hosszú kimaradás | offline > küszöb perc | `long_outage` riasztás |
| UT-A10 | Küszöb configból | módosított `high_latency_ms` | az új küszöb szerint dönt |

### 3.7. Topológia (`test_topology.py`)

| ID | Teszteset | Elvárt eredmény |
|---|---|---|
| UT-T01 | Csomópont létrehozás eszközökből | minden eszköz 1 csomópont, kategóriával |
| UT-T02 | Ismeretlen kategória | `other`, forrás `unknown` |
| UT-T03 | Bizonyított kapcsolat ARP alapján | `type="known"` |
| UT-T04 | Feltételezett kapcsolat | `type="assumed"`, ok kitekintve |
| UT-T05 | Nincs IP-alapú hamis él | azonos alhálózatú, kapcsolat nélküli eszközök között nincs él |

### 3.8. Riportok (`test_reports.py`)

| ID | Teszteset | Elvárt eredmény |
|---|---|---|
| UT-R01 | Napi riport adat | átlag RTT és darabszám egyezik az ismert adatokkal |
| UT-R02 | Riasztás összesítő | típus/súlyosság szerinti darabok helyesek |
| UT-R03 | Kimaradás lista | offline időszakok helyesek |
| UT-R04 | CSV fejléc és sorok | pontos fejléc, sorok száma |
| UT-R05 | PDF generálás | nem üres, `%PDF` fejléccel kezdődik |

## 4. Integrációs tesztek (tervezett)

| ID | Teszteset | Leírás | Elvárt eredmény |
|---|---|---|---|
| IT-01 | `GET /api/health` | TestClient | 200, `{"status": "ok"}` |
| IT-02 | `GET /api/summary` | minta eszközökkel | aktív/offline szám helyes |
| IT-03 | `GET /api/devices` | minta adatok | lista tartalmazza az eszközöket |
| IT-04 | `GET /api/devices/{ip}` nem létezőre | – | 404 |
| IT-05 | `GET /api/alerts?active=true` | aktív és megoldott riasztás | csak aktív jelenik meg |
| IT-06 | Riasztás megoldása API-n | `POST /api/alerts/{id}/resolve` | státusz resolved, majd aktív listában nem szerepel |
| IT-07 | `GET /api/topology` | minta adatok | érvényes node/link struktúra |
| IT-08 | Riport letöltés | `GET /api/reports/{id}/download` | 200, megfelelő Content-Type |
| IT-09 | Monitor ciklus (mock) | 1 ciklus teszt DB-n | mérés + esemény létrejön |
| IT-10 | Teljes ciklus új eszközzel | mock felderítés új IP-vel | `devices` sor + `new_device` alert |

## 5. Manuális tesztesetek

| ID | Teszteset | Lépések | Elvárt eredmény |
|---|---|---|---|
| MT-01 | Telepítés útmutató szerint | Új venv, `pip install -r requirements.txt`, config másolás | `python -m nexora --version` működik |
| MT-02 | Felderítés a tesztlabon | `python -m nexora discover --json` | a lab eszközei megjelennek |
| MT-03 | Ping valós címre | `python -m nexora ping 127.0.0.1` | online, RTT ms |
| MT-04 | Ping elérhetetlen címre | `python -m nexora ping 192.0.2.1` | offline, timeout, nincs összeomlás |
| MT-05 | DNS valós domain | `python -m nexora dns example.com` | IP + válaszidő |
| MT-06 | DNS hibás domain | `python -m nexora dns nonexistent.invalid` | NXDOMAIN hiba |
| MT-07 | Portellenőrzés engedélyezett célon | lokális `http.server 8000` + `nexora ports 127.0.0.1` | 8000 open, service http |
| MT-08 | Portellenőrzés tiltott célon | nem engedélyezett IP | megtagadva, magyarázó üzenet |
| MT-09 | Monitor futtatás | `python -m nexora monitor --once` | mérések az adatbázisban |
| MT-10 | Dashboard megnyitás | `python -m nexora web`, böngésző | kártyák, lista, riasztások, grafikon látszanak |
| MT-11 | Reszponzivitás | böngésző 360 px és 1400 px | használható elrendezés mindkettőn |
| MT-12 | Topológia nézet | dashboard | eszközök, ismert/feltételezett élek jelölve |
| MT-13 | Riport generálás és letöltés | dashboard / CLI | CSV és PDF letöltődik, tartalma helyes |
| MT-14 | Szabályos leállítás | monitor `Ctrl+C` | tiszta leállás, napló bejegyzés |

## 6. Hibás bemenetek (negatív tesztek)

Minden esetben elvárt, hogy a program **ne omoljon össze**, hanem érthető hibát adjon (és ne indítson hálózati műveletet):

| Bemenet | Hol | Elvárt viselkedés |
|---|---|---|
| `ping nem-ip-cim` | CLI / API | validációs hiba |
| `192.168.1.0/33` | CIDR config / CLI | validációs hiba |
| `10.0.0.0/8` | CIDR config | elutasítás méretkorlát miatt |
| `8.8.8.0/24` (publikus) | CIDR config | elutasítás, ha `allow_public=false` |
| `ports --range 1-65535` | CLI | levágás `max_ports`-ra |
| `--range abc` | CLI | validációs hiba |
| `dns ""` / `dns "..."` | CLI | validációs hiba |
| hiányzó config fájl | indítás | magyarázó hibaüzenet, nem traceback |
| hibás YAML | indítás | magyarázó hibaüzenet |
| nem létező eszköz IP-je | API | 404 |
| rossz típusú query paraméter | API | 422 |
| SQL injekciós karakterek | keresés/szűrés | nincs hatás, paraméterezett SQL |
| HTML/JS karakterek eszköz nevében | dashboard | szövegként jelenik meg, nem futtatódik le (`textContent`) |

## 7. Tesztadatok és elvárt eredmények

- Unit tesztekhez: a `tests/fixtures/` minta kimenetei és a `conftest.py` minta eszközei.
- Integrációs tesztekhez: memória SQLite, ismert időpontú minta sorok (pl. 3 mérés 10/20/30 ms → átlag 20 ms).
- Manuális tesztekhez: `docs/11_NETWORK_TESTING.md` tesztlab (saját gép, router, opcionális második gép/mobil, szimulált hibák).

## 8. Tesztelési folyamat és jelentés

1. Fejlesztés közben: a változtatott modul unit tesztje fut (`pytest tests/unit/test_<modul>.py -q`).
2. Munkamenet végén: `pytest -q` (minden teszt) – az eredményt beírni a `docs/10_PROGRESS.md`-be.
3. Hiba esetén: először a tesztet vagy a kódot javítani; soha nem szabad tesztet gyengíteni a zöld eredményért.
4. A 8. hét végén: teljes tesztfutás + manuális forgatókönyvek + eredmény összefoglalása a `README.md`-ben és a `docs/10_PROGRESS.md`-ben.

**Készültségi kritérium:** a fenti tesztek legalább 80%-a automatizált és sikeres, a maradék manuális tesztet a 8. hét végén dokumentáltan lefuttattuk.
