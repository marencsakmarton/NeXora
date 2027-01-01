# 10 – Haladáskövetés (Progress)

> Ezt a fájlt **minden munkamenet végén** frissíteni kell. Új beszélgetés elején innen lehet folytatni.

## Aktuális állapot

| Mező                 | Érték                                                                          |
| -------------------- | ------------------------------------------------------------------------------ |
| Dátum                | 2027-01-01                                                                     |
| Verzió               | 0.1.0 (előkészítés + W1S1–W1S3 + W2S1-W2S3 + W3S1 + W3S2 + W3S3 + W4S1 + W4S2) |
| Aktuális hét         | 4. hét – Monitorozás és adatbázis                                              |
| Aktuális mérföldkő   | M4 – Folyamatos monitorozás SQLite-ba (folyamatban)                            |
| Következő munkamenet | **W4S3** – Monitor folyamat, eseménynapló, naplózás                            |
| Tesztek állapota     | 9 teszt zöld (`pytest -q`) – 4 eszköz + 5 mérés                                |
| Blokkoló hibák       | Nincs                                                                          |

## Elvégzett feladatok
- [x] Megvalósíthatósági elemzés és technológiai döntések (`docs/00_FEASIBILITY_AND_TECH_STACK.md`)
- [x] Project Charter (`docs/01_PROJECT_CHARTER.md`)
- [x] 8 hetes ütemterv (`docs/02_ROADMAP.md`) – 24 munkamenet részletes leírással
- [x] Feladatlista (`docs/03_TASKS.md`)
- [x] Követelmények (`docs/04_REQUIREMENTS.md`)
- [x] Architektúra (`docs/05_ARCHITECTURE.md`)
- [x] Adatbázis-terv (`docs/06_DATABASE.md`)
- [x] Tesztterv (`docs/07_TEST_PLAN.md`)
- [x] Fejlesztői útmutató Arch Linuxhoz (`docs/08_DEVELOPMENT_GUIDE.md`)
- [x] Változásnapló (`docs/09_CHANGELOG.md`)
- [x] Haladáskövetés (`docs/10_PROGRESS.md`)
- [x] Hálózati tesztelési útmutató (`docs/11_NETWORK_TESTING.md`)
- [x] Felhasználói kézikönyv (`docs/12_USER_MANUAL.md`)
- [x] Indulási útmutató (`docs/13_START_GUIDE.md`)
- [x] Git/GitHub tananyag (`docs/14_GITHUB_GUIDE.md`)
- [x] `README.md`, `.gitignore`, `config/config.example.yaml`, `requirements.txt`, `pyproject.toml`
- [x] Mappastruktúra létrehozva
- [x] W1S1 – Fejlesztői környezet, venv, Git repo és első push (2026-12-15)
- [x] W1S2 – Config betöltés, csomagváz, `python -m nexora` CLI (2026-12-16)
- [x] W1S3 – Ping prototípus (`diagnostics/ping.py`) (2026-12-17)
- [x] W2S1 – Címek, alhálózatok, konfiguráció-validáció (2026-12-20)
- [x] W2S2 – Ping sweep felderítés (2026-12-23)
- [x] W2S3 – ARP, hosztnév, `Device` modell, JSON lista (2026-12-23)
- [x] W3S1 – Ping véglegesítése: loss %, RTT statisztika, timeout (2026-12-25)
- [x] W3S2 – DNS diagnosztika dnspythonnal (2026-12-28)
- [x] W3S3 – Portellenőrzés és egységes CLI (2026-12-31)
- [x] W4S1 – SQLite séma, init, `schema_version` (2026-12-31)
- [x] W4S2 – Repository-k: devices.py, measurements.py, első pytest tesztek

 ## Folyamatban lévő feladatok

- Nincs. (A következő lépés a W4S3 munkamenet.)

## Hátralévő feladatok (összefoglaló)

- 1. hét: kész (M1 teljesítve)
- 2. hét: kész (M2 teljesítve)
- 3. hét: kész (M3 teljesítve)
- 4. hét: W4S3 → M4
- 5. hét: W5S1, W5S2, W5S3 → M5
- 6. hét: W6S1, W6S2, W6S3 → M6
- 7. hét: W7S1, W7S2, W7S3 → M7
- 8. hét: W8S1, W8S2, W8S3 → M8 (v1.0.0 kiadás)
- Opcionális bővítések: EXT-1 – EXT-6

Részletek: `docs/02_ROADMAP.md`, `docs/03_TASKS.md`.

## Következő munkamenet pontos feladata

**W4S3 – Monitor folyamat, eseménynapló, naplózás (60 perc)**

1. `src/nexora/logging_setup.py`: a Python `logging` beállítása (fájlba és konzolra, szint a configból).
2. `src/nexora/storage/events.py`: esemény írása (`add_event`) és lekérdezése (`list_events`) az `events` táblából.
3. `src/nexora/monitoring/monitor.py`: mérési ciklus `asyncio`-szal; egy eszköz pingelése, az eredmény mentése a `measurements` táblába, esemény írása.
4. `python -m nexora monitor [--once]`: a monitor indítása; `--once` esetén egyetlen mérés, majd kilépés; Ctrl+C-ra szép leállás.
5. `tests/unit/test_storage_events.py`: esemény írása és lekérdezése; legalább 1–2 új teszt a monitor egy lépésére.

Elfogadási kritérium: `--once` után mérés + event mentve; Ctrl+C szép leállás.
Részletek: `docs/02_ROADMAP.md` → W4S3.
## Munkamenet-napló
Minden munkamenet végén másolható sablon:

```markdown
### Munkamenet W?S? – ÉÉÉÉ-HH-NN (időtartam: __ perc)
- Elvégzett feladatok:
- Módosított / létrehozott fájlok:
- Újonnan megtanult fogalmak:
- Hibák és megoldásuk:
- Tesztek eredménye (`pytest -q`):
- Aktuális projektállapot:
- Következő munkamenet pontos feladata:
  
```

```markdown
### Munkamenet W1S1 – 2026-12-15 (időtartam: 90 perc)
- Elvégzett feladatok:
	  venv létrehozása
	  függőségek telepítése
	  Git repo inicializálása (main ág)
	  Github repo létrehozása
	  első commit és push
- Módosított / létrehozott fájlok:
	  .gitignore (2 új sor)
	  .git/.
	  .venv/ (nem kerül a repóba)
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
	  virtuális környezet (venv)
	  git init
	  git add
	  staging area
	  .gitignore
	  main ág
	  remote
	  push
- Hibák és megoldásuk:
	pip install ERRNO2 - rossz mappából futtatva;
		megoldás: .venv/Scripts/pip.exe
	git init master ágat csinált
		megoldás: git branch -m main
- Tesztek eredménye (`pytest -q`):
	  "no tests ran"
- Aktuális projektállapot:
	  0.1.0
- Következő munkamenet pontos feladata:
	  W1S2 - config betöltés
	  csomagváz
	  python -m nexora CLI
```

```markdown
### Munkamenet W1S2 – 2026-12-16 (időtartam: 180 perc)
- Elvégzett feladatok:
	  PyYAML felvétele
	  config/config.yaml létrehozva helyben a példából
	  src/nexora/__init__.py (__version__ = "0.1.0")
	  config.py (ConfigError, DEFAULT_CONFIG_PATH, load_config, validáció)
	  __main__.py (CLI: --version, --config, magyar hiba ConfigError esetén)
	  src/nexora/ csomagvázak, mappák
- Módosított / létrehozott fájlok:
	  src/nexora/__init__.py
	  src/nexora/config.py
	  src/nexora/__main__.py
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
	  config/config.yaml (helyi, gitignore védi)
- Újonnan megtanult fogalmak:
	  YAML betöltés (yaml.safe_load)
	  argparse opciók
	  python -m
	  belépési pont (__main__.py)
	  saját kivétel (ConfigError)
	  modulszintű import
- Hibák és megoldásuk:
	  No module named nexora.__main__
		  megoldás: __main__.py pótolva
		ImportError: cannot import name 'any' from 'typing'
			megoldás: from typing import any javítva from typing import Any-ra
		git commit után >
			megoldás: idézőjel nem volt bezárva
- Tesztek eredménye (`pytest -q`):
	  Nincs még teszt.
- Aktuális projektállapot:
	  0.1.0 - W1S2 kész W1S3 következik
- Következő munkamenet pontos feladata:
	W1S3 - ping prototípus.
```

```markdown
### Munkamenet W1S3 – 2026-12-17 (időtartam: 180 perc)
- Elvégzett feladatok:
	  src/nexora/diagnostics/__init__.py létrehozva
	  src/nexora/diagnostics/ping.py (PingResult, ping_host, platformfüggő paraméterek)
	  ping alparancs a src/nexora/__main__.py-ban (target, --count, --timeout)
	  ping próba 127.0.0.1-re sikeres
- Módosított / létrehozott fájlok:
	  src/nexora/diagnostics/__init__.py
	  src/nexora/diagnostics/ping.py
	  src/nexora/__main__.py
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
	  ICMP ping, RTT, csomagvesztés
	  subprocess.run
	  dataclass
	  reguláris kifejezés a ping kimenetére
	  platformfüggő kapcsolók (Linux -c/-W, Windows -n/-w)
- Hibák és megoldásuk:
	  TypeError: PingResult.__init__() got an unexpected keyword argument 'target'
		  megoldás: a target mező pótolva a PingResult dataclassbe
- Tesztek eredménye (`pytest -q`):
	  Nincs még teszt.
- Aktuális projektállapot:
	  0.1.0 - W1S3 kész, M1 teljesítve, W2S1 következik
- Következő munkamenet pontos feladata:
	  W2S1 - CIDR validáció, src/nexora/network.py, scripts/local_net.sh, config/config.yaml
```

```markdown
### Munkamenet W2S1 – 2026-12-20 (időtartam: 120 perc)
- Elvégzett feladatok:
	  src/nexora/network.py (load_allowed_networks: CIDR parse, privát ellenőrzés, méretkorlát)
	  scripts/local_net.sh segédszkript
	  config/config.yaml: saját alhálózat és célpontok beírva
	  hibás CIDR, túl nagy tartomány, publikus cím elutasítva, magyar üzenettel
- Módosított / létrehozott fájlok:
	  src/nexora/network.py
	  scripts/local_net.sh
	  config/config.yaml (helyi, gitignore védi)
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
	  CIDR jelölés, hálózati és broadcast cím
	  ipaddress.IPv4Network, is_private, num_addresses
	  strict=True és a hosztbitek
	  méretkorlát számítása
- Hibák és megoldásuk:
	  SyntaxError: idézőjel hiányzott a tesztkódban
	  NameError: target nem volt definiálva (a régi append maradt)
- Tesztek eredménye (`pytest -q`):
	  Nincs még teszt.
- Aktuális projektállapot:
	  0.1.0 - W2S1 kész, W2S2 következik
- Következő munkamenet pontos feladata:
	  W2S2 - ping sweep, src/nexora/discovery/scanner.py, discover alparancs

```

```markdown
### Munkamenet W2S2 – 2026-12-23 (időtartam: 55 perc)
- Elvégzett feladatok:
	  scripts/local_net.sh elírás javítva (Alapértelmezett)
	  src/nexora/discovery/__init__.py létrehozva
		  src/nexora/discovery/scanner.py (ping_sweep, ThreadPoolExecutor, rendezett találati lista)
	  discover alparancs a src/nexora/__main__.py-ban (címek száma, találatok, futásidő)
	  ping sweep próba: 192.168.10.0/24 -> 3 élő cím, kb. 8 s
- Módosított / létrehozott fájlok:
	  src/nexora/discovery/__init__.py
	  src/nexora/discovery/scanner.py
	  src/nexora/__main__.py
	  scripts/local_net.sh
	  docs/03_TASKS.md
	  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
	  szál (thread) és szálcsoport (ThreadPoolExecutor)
	  Future objektum, submit, result
	  concurrent.futures, with blokk
	  időmérés time.perf_counter
	  argparse alparancs hozzáadása (add_parser)
- Hibák és megoldásuk:
	  result == success: a mező helyes neve result.success
	  list.append: saját lista kellett (alive = [])
	  ModuleNotFoundError: nexora -> venv nem volt aktiválva
	  time.prf_counter elírás -> time.perf_counter
	  discover hiányzó alparancs, subparsers.add -> subparsers.add_parser
	  {elapsed:1f} -> {elapsed:.1f}
	  első /24-es futásnál csak a router jelent meg; a következő futásnál mind a 3 cím
- Tesztek eredménye (pytest -q):
	  Nincs még teszt.
- Aktuális projektállapot:
	  0.1.0 - W2S2 kész, W2S3 következik
- Következő munkamenet pontos feladata:
	  W2S3 - ARP, hostnév, Device modell, JSON lista
```

```markdown
### Munkamenet W2S3 – 2026-12-23 (időtartam: 80 perc)
- Elvégzett feladatok:
  src/nexora/discovery/arp.py (read_arp_table: Linux ip neigh, Windows arp -a; {ip: mac})
  src/nexora/discovery/hostname.py (resolve_hostname: hostnév vagy None, rövid timeout)
  src/nexora/models.py (Device dataclass: ip, mac, hostname, status, device_type, is_known, first_seen, last_seen)
  src/nexora/__main__.py (discover --json: Device lista JSON-ban; 0,5 s várakozás a ping sweep után)
- Módosított / létrehozott fájlok:
  src/nexora/discovery/arp.py
  src/nexora/discovery/hostname.py
  src/nexora/models.py
  src/nexora/__main__.py
  docs/03_TASKS.md
  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
  ARP tábla olvasása platformfüggően
  névfeloldás (socket.gethostbyaddr) és timeout
  dataclass mezők None-nal (ismeretlen adat jelölése)
  JSON kimenet időpontokkal (isoformat)
- Hibák és megoldásuk:
  SyntaxError a discover blokkban (régi sorok bent maradtak; behúzás javítva)
  discover ág nem futott le (if args.command 8 szóközzel volt, kijjebb hozva)
  saját IP mac-je null (ARP tábla nem tartalmazza a helyi gépet – elvárt)
- Tesztek eredménye (pytest -q):
  Nincs még teszt.
- Aktuális projektállapot:
  0.1.0 - W2S3 kész, M2 teljesítve, W3S1 következik
- Következő munkamenet pontos feladata:
  W3S1 - Ping véglegesítése
```

```markdown
### Munkamenet W3S1 – 2026-12-25 (időtartam: 95 perc)
- Elvégzett feladatok:
  src/nexora/diagnostics/ping.py (PingResult: sent, received, rtt_min_ms, rtt_avg_ms, rtt_max_ms, status; _parse_counts, _parse_rtt_stats)
  Linux ping statisztika sor feldolgozása; timeout és hiba esetén status="offline", nincs kivétel
  src/nexora/config.py (ping.count, ping.timeout_sec ellenőrzés)
  src/nexora/__main__.py (ping összefoglaló: állapot, csomagok, veszteség, RTT min/avg/max; config értékek alapértelmezésként)
- Módosított / létrehozott fájlok:
  src/nexora/diagnostics/ping.py
  src/nexora/config.py
  src/nexora/__main__.py
  docs/03_TASKS.md
  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
  több csoportos regex (group(1), group(2), group(3))
  min/avg/max RTT sor parse-olása
  állapot mező (online/offline) az eredményben
  config értékek használata alapértelmezésként
- Hibák és megoldásuk:
  _parse_counts 0, 0-t adott: hiányzó vessző a "transmitted" után a mintában
  discover --json [] másik hálózaton: az allowed_cidrs a régi alhálózatra mutat (nem hiba)
- Tesztek eredménye (pytest -q):
  Nincs még teszt.
- Aktuális projektállapot:
  0.1.0 - W3S1 kész, W3S2 következik
- Következő munkamenet pontos feladata:
  W3S2 - DNS diagnosztika dnspythonnal
```

```markdown
### Munkamenet W3S2 – 2026-12-28 (időtartam: 105 perc)
- Elvégzett feladatok:
  src/nexora/diagnostics/dns.py (DnsResult dataclass, resolve_domain: dnspython Resolver, válaszidő ms-ban, hibaágak NXDOMAIN, NO_ANSWER, TIMEOUT, NO_NAMESERVERS)
  domain validáció (SEC-10): üres/hibás domain → INVALID_DOMAIN, hibás szerver IP → INVALID_SERVER, lekérdezés nélkül
  src/nexora/__main__.py (dns alparancs: domain, --server; config dns.server és dns.timeout_sec használata)
- Módosított / létrehozott fájlok:
  src/nexora/diagnostics/dns.py
  src/nexora/__main__.py
  docs/03_TASKS.md
  docs/10_PROGRESS.md
- Újonnan megtanult fogalmak:
  DNS feloldás, A rekord, rekurzív névszerver
  dnspython dns.resolver.Resolver, lifetime és timeout
  kivételtípusok: NXDOMAIN, NoAnswer, LifetimeTimeout, NoNameservers
  domain név szabályai, regex validáció
  ipaddress.ip_address a szerver ellenőrzésére
- Hibák és megoldásuk:
  ModuleNotFoundError: venv nem volt aktív / más Python; python -m pip install dnspython
  time.perf.counter() elírás → time.perf_counter()
  hiányzó import dns.resolver
  domain == server rossz feltétel → if server:
  vessző a dataclass mezők végén (tuple lett) → vessző nélkül, soronként
  "domain," és args.commadn elírás
  "!" a bash-ben történelem-hivatkozás → aposztrófba tett parancs
  siker/hiba ág felcserélése a dns ágban
- Tesztek eredménye (`pytest -q`):
  Nincs még teszt.
- Aktuális projektállapot:
  0.1.0 - W3S2 kész, W3S3 következik
- Következő munkamenet pontos feladata:
  W3S3 - Portellenőrzés és egységes CLI
```

```markdown
### Munkamenet W3S3 – 2026-12-31 (időtartam: 80 perc)
- Elvégzett feladatok:
  src/nexora/diagnostics/ports.py (SERVICES, PortResult, check_port, scan_ports, parse_range; open/closed/filtered állapot)
  portszám-korlát érvényesítése (max_ports, lista levágása 64-re, SEC-04)
  ports alparancs a src/nexora/__main__.py-ban (ip, --range; config ports.timeout_sec, max_ports, default_range)
  allowed_targets ellenőrzés: nem engedélyezett célpont → magyar hibaüzenet, return 1
  hibás tartomány kezelése (abc, 0-70000) → magyar hibaüzenet
  próbák: http.server 8080 + 8070-8090 tartomány → 8080 open; 1-65535 → 64 port
- Módosított / létrehozott fájlok:
  src/nexora/diagnostics/ports.py
  src/nexora/__main__.py
  docs/03_TASKS.md
  docs/10_PROGRESS.md
  config/config.yaml (helyi, gitignore védi)
- Újonnan megtanult fogalmak:
  TCP handshake, nyitott/zárt/szűrt port, connect_ex
  szolgáltatásnevek szótára (SERVICES)
  ThreadPoolExecutor a portok párhuzamos vizsgálatához
  portszám-korlát (SEC-04) és célengedély (allowed_targets)
  porttartomány értelmezése (80, 1-1024, 22,80,443)
- Hibák és megoldásuk:
  OSError: Address already in use (8000) → 8080-as port használata
  invalid choice: 'ports' → hiányzó ports_parser a build_parser-ben
  conflicting subparser: ports → duplikált ports_parser blokk, az egyik törölve
  NameError: results → result = scan_ports helyett results = scan_ports
  "a célpont nem engedélyezett: 127.0.0.1" → 127.0.0.1 felvétele a helyi config ports.allowed_targets listájába
- Tesztek eredménye (`pytest -q`):
  Nincs még teszt.
- Aktuális projektállapot:
  0.1.0 - W3S3 kész, M3 teljesítve, W4S1 következik
- Következő munkamenet pontos feladata:
  W4S1 - SQLite séma, init, schema_version
```

```markdown
### Munkamenet W4S1 – 2026-12-31 (időtartam: 50 perc)
- Elvégzett feladatok: SQLite séma (`schema.sql`), kapcsolatkezelés és init (`db.py`), `python -m nexora db init` parancs. Az init kétszer lefutott hibátlanul, 11 tábla + `sqlite_sequence`.
- Módosított / létrehozott fájlok: `src/nexora/storage/__init__.py`, `src/nexora/storage/schema.sql`, `src/nexora/storage/db.py`, `src/nexora/__main__.py`, `docs/03_TASKS.md`, `docs/10_PROGRESS.md`.
- Újonnan megtanult fogalmak: SQLite tábla, elsődleges kulcs, `AUTOINCREMENT`, `PRAGMA foreign_keys`, `sqlite3.Row`, `executescript`, idempotens init.
- Hibák és megoldásuk: `path::` elírás a `db.py`-ban (dupla kettőspont → `SyntaxError`); hiányzó `conn = get_connection(path)` és `conn = sqlite3.connect(path)` sorok (`NameError`); hiányzó `path = Path(path)` (`AttributeError`, mert a configból szöveg jön). Mindhárom javítva.
- Tesztek eredménye (`pytest -q`): nincs még teszt (a W4S2 hozza).
- Aktuális projektállapot: 0.1.0 – SQLite séma és init kész, W4S2 következik.
- Következő munkamenet pontos feladata: W4S2 – Repository-k és első pytest tesztek.
```

```markdown
### Munkamenet W4S2 – 2027-01-01 (időtartam: 100 perc)
- Elvégzett feladatok: `devices.py` öt függvénye (`upsert_device`, `get_by_ip`, `get_by_mac`, `list_devices`, `set_status`), `measurements.py` négy függvénye (`add_measurement`, `get_latest_for_device`, `get_history`, `get_average_rtt`), `tests/conftest.py` `db_connection` fixture, 4 eszköz-teszt és 5 mérés-teszt.
- Módosított / létrehozott fájlok: `src/nexora/storage/devices.py`, `src/nexora/storage/measurements.py`, `tests/conftest.py`, `tests/unit/test_storage_devices.py`, `tests/unit/test_storage_measurements.py`, `docs/03_TASKS.md`, `docs/10_PROGRESS.md`.
- Újonnan megtanult fogalmak: `INSERT ... ON CONFLICT DO UPDATE`, `COALESCE(excluded.x, devices.x)`, `cur.lastrowid`, `UPDATE` után nincs `fetchone()`, `AVG()` üres táblánál `NULL`, pytest fixture (`yield`), `pytest.raises`.
- Hibák és megoldásuk: elírt kulcsok (`reveived`, `get_latst_for_device`); a fájl neve `measurement.py` volt a `measurements.py` helyett (`ModuleNotFoundError`); teszt függvény neve nem `test_`-tel kezdődött; hiányzó import (`NameError`); behúzási hiba; `device_id: =` (`SyntaxError`); `set_status` hívásából hiányzó `device_id`; a `mac` felülírása `NULL`-lal (megoldás: `COALESCE`). Mind javítva.
- Tesztek eredménye (`pytest -q`): 9 passed (4 eszköz + 5 mérés).
- Aktuális projektállapot: 0.1.0 – repository-k és tesztek kész, W4S3 következik.
- Következő munkamenet pontos feladata: W4S3 – Monitor folyamat, eseménynapló, naplózás.
```