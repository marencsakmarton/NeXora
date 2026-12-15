# 02 – Fejlesztési ütemterv (Roadmap)

A NeXora fejlesztése **8 hét**, heti **3 munkamenet**, munkamenetenként **30–60 perc** (iskolai lyukasórák). Egy hét kb. 2–3 óra, a teljes projekt kb. **22–26 óra**.

Jelölések:
- Munkamenet azonosító: `W<het>S<sesion>` (pl. `W1S2` = 1. hét, 2. munkamenet).
- Prioritás: **P0** = kötelező az alapverzióhoz, **P1** = fontos, **P2** = opcionális bővítés.
- Minden hét végén egy **mérföldkő** van. A következő hét csak akkor indul, ha a mérföldkő elfogadási kritériuma teljesül.
- Minden munkamenet után frissíteni kell a `docs/03_TASKS.md` és `docs/10_PROGRESS.md` fájlokat, és commitolni.

## Áttekintő táblázat

| Hét | Téma | Munkamenetek | Összidő | Mérföldkő |
|---|---|---|---|---|
| 1 | Projektindítás, fejlesztői környezet | W1S1 – W1S3 | ~2,5 óra | M1: Repo + környezet + első ping prototípus |
| 2 | Eszközfelderítés | W2S1 – W2S3 | ~2,5 óra | M2: Működő eszközfelderítés a tesztlabból |
| 3 | Hálózati diagnosztika | W3S1 – W3S3 | ~3 óra | M3: Ping, DNS, portellenőrzés CLI-ból |
| 4 | Monitorozás és adatbázis | W4S1 – W4S3 | ~3 óra | M4: Folyamatos monitorozás SQLite-ba mentve |
| 5 | Riasztási rendszer | W5S1 – W5S3 | ~3 óra | M5: Riasztási motor és szabályok tesztelve |
| 6 | Webes dashboard | W6S1 – W6S3 | ~3,5 óra | M6: Dashboard böngészőből működik |
| 7 | Topológia és riportkészítés | W7S1 – W7S3 | ~3,5 óra | M7: Topológia + CSV/PDF riportok |
| 8 | Tesztelés és véglegesítés | W8S1 – W8S3 | ~3 óra | M8: v1.0 kiadás, portfólió kész |

## Függőségek

```mermaid
flowchart TD
    W1[1. hét: Környezet + ping prototípus] --> W2[2. hét: Felderítés]
    W1 --> W3[3. hét: Diagnosztika]
    W2 --> W3
    W3 --> W4[4. hét: Monitorozás + DB]
    W4 --> W5[5. hét: Riasztások]
    W4 --> W6[6. hét: Dashboard + API]
    W5 --> W6
    W4 --> W7[7. hét: Topológia + riportok]
    W6 --> W7
    W5 --> W8[8. hét: Tesztelés + kiadás]
    W6 --> W8
    W7 --> W8
```

---

# 1. hét – Projektindítás és fejlesztői környezet

**Heti cél:** működő fejlesztői környezet Arch Linuxon, Git repó a GitHubon, alap projektstruktúra, első működő ping prototípus.
**Mérföldkő (M1):** a repó elérhető a GitHubon, a `pytest` lefut (0 teszt is), és a ping prototípus egy valós címre mér.

## W1S1 – Fejlesztői környezet és GitHub repó létrehozása (60 perc)

1. **Feladat neve:** Arch Linux környezet, Python venv, Git beállítás, repó és mappastruktúra.
2. **Pontos cél:** minden eszköz készen álljon a kódolásra, és a projekt dokumentációs váza felkerüljön a GitHubra.
3. **Elméleti háttér:** virtuális környezet (venv) = izolált Python csomagok; Git = helyi verziókezelés; GitHub = távoli tároló; commit = pillanatkép; push = feltöltés.
4. **Mit kell megtanulnod?** `pacman` csomagtelepítés, `python -m venv`, `pip`, `.gitignore` működése, `git init/status/add/commit/remote/push`, GitHub repo létrehozása.
5. **Technológiák:** Arch Linux, Python 3.12+, venv, pip, Git, GitHub.
6. **Végrehajtási lépések:**
   1. `sudo pacman -S python python-pip git iputils iproute2`
   2. `python --version` (3.12+ legyen), `git --version`
   3. `git config --global user.name "..."`, `git config --global user.email "..."`, `git config --global init.defaultBranch main`
   4. Projektmappában `python -m venv .venv`, majd `source .venv/bin/activate`
   5. `pip install --upgrade pip`
   6. GitHubon új **public** repo `NeXora` (README nélkül, mert van helyi README).
   7. A kész `.gitignore`, `README.md`, `docs/` mappát felvenni: `git init`, `git add .`, `git commit -m "docs: initial project documentation"`, `git remote add origin ...`, `git push -u origin main`.
   8. A `docs/14_GITHUB_GUIDE.md` alapján ellenőrizzük a státuszt.
7. **Fájlok:** `README.md`, `.gitignore`, `docs/*`, `src/`, `tests/`, `config/`, `scripts/`, `reports/`, `logs/`, `data/` mappák.
8. **Kézzelfogható eredmény:** GitHubon elérhető repó a dokumentációval; helyi Python venv aktív.
9. **Hogyan ellenőrizd?** `git status` tiszta, `git log --oneline` mutatja a commitot, a GitHub oldalon láthatók a fájlok, `pip list` működik a venv-ben.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** `git push` sikeres; a repóban nincs `.venv`, adatbázis, napló; a venv aktiválható.

## W1S2 – Konfiguráció és az első Python modul (45 perc)

1. **Feladat neve:** `config` betöltés, projektcsomag váz, CLI belépési pont.
2. **Pontos cél:** a program olvassa a YAML konfigurációt, és a `python -m nexora` parancs fusson le egy egyszerű üzenettel.
3. **Elméleti háttér:** Python csomag (`__init__.py`), `pyproject.toml` / `src/` elrendezés, YAML konfiguráció, `argparse` parancssor.
4. **Mit kell megtanulnod?** modulok és csomagok importálása, `src/` layout, `pathlib`, YAML betöltés, alap hibakezelés (`FileNotFoundError`, hiányzó kulcs).
5. **Technológiák:** Python, PyYAML, `argparse`, `pathlib`.
6. **Végrehajtási lépések:**
   1. `pip install pyyaml`
   2. `requirements.txt` létrehozása a tervezett függőségekkel.
   3. `config/config.example.yaml` létrehozása a `docs/05_ARCHITECTURE.md` szerinti kulcsokkal (network, ping, ports, dns, monitor, alerts, web).
   4. `config/config.yaml` másolása a példából (ez gitignore-olt).
   5. `src/nexora/__init__.py`, `src/nexora/config.py` (betöltés + alap validáció), `src/nexora/__main__.py` (argparse: `--version`, `--config`).
   6. `pip install -e .` a `pyproject.toml` segítségével.
7. **Fájlok:** `requirements.txt`, `pyproject.toml`, `config/config.example.yaml`, `src/nexora/__init__.py`, `src/nexora/config.py`, `src/nexora/__main__.py`.
8. **Kézzelfogható eredmény:** `python -m nexora --version` kiírja a verziót, a konfiguráció betöltődik.
9. **Hogyan ellenőrizd?** futtasd a parancsot; szándékosan rontsd el a config fájl nevét → érthető hibaüzenet jelenjen meg.
10. **Becsült idő:** 45 perc.
11. **Elfogadási kritérium:** hibás vagy hiányzó config esetén a program nem omlik össze, hanem magyarázó hibát ad; a `config.yaml` nincs a gitben.

## W1S3 – Első ping prototípus és hálózati alapok (45 perc)

1. **Feladat neve:** Ping mérés prototípus `diagnostics/ping.py`.
2. **Pontos cél:** egy IP-cím pingelése, a válaszidő és a csomagvesztés kiolvasása, egységes eredményobjektum visszaadása.
3. **Elméleti háttér:** ICMP echo request/reply, TTL, RTT, packet loss, `ping -c 1` kimenet Linuxon, `subprocess.run`.
4. **Mit kell megtanulnod?** ICMP működése, `subprocess` biztonságos használata, kimenet feldolgozása, egyszerű adatosztály (`dataclass`), időmérés.
5. **Technológiák:** Python, `subprocess`, `dataclasses`, `re`, Linux `ping`.
6. **Végrehajtási lépések:**
   1. Kézzel: `ping -c 1 -W 1 127.0.0.1` és `ping -c 1 -W 1 1.1.1.1` – figyeld meg a kimenetet (Linux és Windows eltér!).
   2. `src/nexora/diagnostics/ping.py`: `PingResult` dataclass (`target`, `success`, `rtt_ms`, `packet_loss_pct`, `error`) és `ping_host(target, count, timeout)` függvény.
   3. Platformfüggő paraméterek: Linux `-c`, `-W`; Windows `-n`, `-w` (ezeket egy kis segédfüggvény adja).
   4. `python -m nexora ping 127.0.0.1` alparancs bekötése.
   5. Próbáld ki elérhető és nem létező címre is (pl. `192.0.2.1`, dokumentációs cím).
7. **Fájlok:** `src/nexora/diagnostics/__init__.py`, `src/nexora/diagnostics/ping.py`, `src/nexora/__main__.py`.
8. **Kézzelfogható eredmény:** `python -m nexora ping 127.0.0.1` kiírja, hogy online, és az RTT-t ms-ban.
9. **Hogyan ellenőrizd?** elérhető cím → success, RTT szám; elérhetetlen cím → success=False, hibaüzenet, a program nem áll le.
10. **Becsült idő:** 45 perc.
11. **Elfogadási kritérium:** a `ping_host` függvény mindkét esetben gyorsan (≤ 3 s) visszatér értelmes eredménnyel; a kód a `docs/08_DEVELOPMENT_GUIDE.md` stílusát követi.

**M1 mérföldkő:** repo + környezet + működő ping prototípus, commitolva és pusholva.

---

# 2. hét – Hálózati eszközök felderítése

**Heti cél:** a konfigurált alhálózat eszközeinek felderítése IP, MAC, hostnév adatokkal.
**Mérföldkő (M2):** `python -m nexora discover` megtalálja a tesztlab eszközeit, és JSON-ban kiírja őket.

## W2S1 – Címek, alhálózatok, konfiguráció-validáció (45 perc)

1. **Feladat neve:** Hálózati tartomány kezelése és érvényesítése.
2. **Pontos cél:** a konfigurációban megadott CIDR érvényesítése és a vizsgálandó IP-k listázása biztonságos korláttal.
3. **Elméleti háttér:** IPv4 cím, alhálózat, CIDR jelölés, hálózati és broadcast cím, privát tartományok.
4. **Mit kell megtanulnod?** `ipaddress` modul (`ip_network`, `ip_address`, `hosts()`), privat cím ellenőrzése, méretkorlát.
5. **Technológiák:** Python `ipaddress`.
6. **Végrehajtási lépések:**
   1. Olvasd el a `docs/11_NETWORK_TESTING.md` 1. szakaszát a tesztlabról.
   2. `src/nexora/network.py`: `load_allowed_networks(config)` – CIDR lista → `IPv4Network` objektumok; elutasítja a nem privát tartományt, hacsak nincs engedélyezve; hiba, ha a tartomány > 254 cím.
   3. `scripts/local_net.sh` (segédszkript): megmutatja a géped IP-jét és alhálózatát (`ip -4 addr`, `ip route`).
   4. Írd be a saját teszt alhálózatodat a `config/config.yaml`-ba.
7. **Fájlok:** `src/nexora/network.py`, `scripts/local_net.sh`, `config/config.yaml`.
8. **Kézzelfogható eredmény:** a program kiírja a vizsgálandó IP-k darabszámát (pl. 254) a saját alhálózatra.
9. **Hogyan ellenőrizd?** próbáld meg érvénytelen CIDR-rel (`192.168.1.0/33`), túl nagy tartománnyal (`10.0.0.0/8`), publikus címmel (`8.8.8.0/24`) → mindegyik elutasítva, magyarázattal.
10. **Becsült idő:** 45 perc.
11. **Elfogadási kritérium:** csak privát, legfeljebb /24 tartomány engedélyezett alapértelmezés szerint; hibás bemenet érthető hibaüzenetet ad.

## W2S2 – Ping sweep felderítés (60 perc)

1. **Feladat neve:** Hálózat pásztázása ICMP-vel (ping sweep).
2. **Pontos cél:** az alhálózat összes címének pingelése párhuzamosan, a válaszolók listája.
3. **Elméleti háttér:** ping sweep, időkorlát, párhuzamosság szálakkal, `ThreadPoolExecutor`.
4. **Mit kell megtanulnod?** `concurrent.futures`, szálak és sebesség, időkorlát kezelése, alap naplózás.
5. **Technológiák:** Python `concurrent.futures`, korábbi `ping.py`.
6. **Végrehajtási lépések:**
   1. `src/nexora/discovery/__init__.py`, `scanner.py`: `ping_sweep(network, workers=32)` → válaszoló IP-k.
   2. Minden IP-re a `ping_host` egy példányát futtatja (timeout 1 s, 1 csomag).
   3. A `docs/04_REQUIREMENTS.md` SEC-03 szerinti korlát betartása.
   4. `python -m nexora discover` alparancs: listázza a talált IP-ket és az időtartamot.
7. **Fájlok:** `src/nexora/discovery/scanner.py`, `src/nexora/__main__.py`.
8. **Kézzelfogható eredmény:** kb. 10–30 másodperc alatt végigmegy egy /24-es hálózat, és felsorolja az élő IP-ket.
9. **Hogyan ellenőrizd?** a tesztlab eszközei (legalább a saját géped és a router) megjelennek; közben `logs/nexora.log` tartalmazza a műveletet.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a sweep befejeződik hibával is (ha egy cím nem elérhető), és nem fut a konfigurált korlátnál több címre.

## W2S3 – ARP, hostnév és eszközmodell (60 perc)

1. **Feladat neve:** MAC-cím és hostnév lekérdezése, `Device` adatmodell.
2. **Pontos cél:** a talált eszközök kiegészítése MAC-címmel és hostnévvel, majd egységes `Device` objektumokká alakítása.
3. **Elméleti háttér:** ARP protokoll, ARP tábla (`ip neigh`), reverse DNS (PTR), ismeretlen adat kezelése.
4. **Mit kell megtanulnod?** ARP tábla kiolvasása, `socket.gethostbyaddr`, `dataclass`, `Optional` mezők, ismeretlen vs. ismert adat megkülönböztetése.
5. **Technológiák:** Python `subprocess`, `socket`, `dataclasses`.
6. **Végrehajtási lépések:**
   1. `src/nexora/discovery/arp.py`: `read_arp_table()` → `{ip: mac}` (Linux `ip neigh`, Windows `arp -a`).
   2. `src/nexora/discovery/hostname.py`: `resolve_hostname(ip)` → hostnév vagy `None` (rövid timeouttal).
   3. `src/nexora/models.py`: `Device` dataclass (`ip`, `mac`, `hostname`, `status`, `device_type`, `is_known`, `first_seen`, `last_seen`; az ismeretlen mezők `None`-ok).
   4. A `discover` parancs JSON-t ír ki (`--json`), minden eszközre a fenti adatokkal.
   5. A ping sweep után kis várakozás (pl. 0,5 s), hogy az ARP tábla feltöltődjön.
7. **Fájlok:** `src/nexora/discovery/arp.py`, `src/nexora/discovery/hostname.py`, `src/nexora/models.py`, `src/nexora/discovery/scanner.py`.
8. **Kézzelfogható eredmény:** a felsorolt eszközöknél látszik a MAC (legalább a saját gépednél és a routernél), ahol nem deríthető ki, ott `null`.
9. **Hogyan ellenőrizd?** hasonlítsd össze a `ip neigh` kimenetével; egy nem létező címre a `hostname` ne omlik össze.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** minden eszköz `Device` objektumként jelenik meg; az ismeretlen adat `None`, nem kitalált érték.

**M2 mérföldkő:** működő eszközfelderítés IP/MAC/hostnév adatokkal, commitolva.

---

# 3. hét – Hálózati diagnosztika

**Heti cél:** ping részletesebb mérései, DNS diagnosztika, korlátozott portellenőrzés, egységes CLI.
**Mérföldkő (M3):** a `nexora` CLI-ból ping, dns és ports parancsok működnek, hibás bemenetre jól viselkednek.

## W3S1 – Ping véglegesítése: packet loss, timeout, hibakezelés (45 perc)

1. **Feladat neve:** `ping_host` bővítése és megerősítése.
2. **Pontos cél:** több csomagos mérés, pontos packet loss és RTT (min/avg/max), időkorlát és hibaüzenetek.
3. **Elméleti háttér:** ICMP csomagok, timeout, packet loss számítás, kimenetformátumok különbségei.
4. **Mit kell megtanulnod?** reguláris kifejezések és szövegfeldolgozás, kivételkezelés (`TimeoutExpired`, `CalledProcessError`), számított mezők dataclassben.
5. **Technológiák:** Python `subprocess`, `re`, `dataclasses`.
6. **Végrehajtási lépések:**
   1. `PingResult` bővítése: `sent`, `received`, `packet_loss_pct`, `rtt_min_ms`, `rtt_avg_ms`, `rtt_max_ms`, `status`.
   2. A `ping -c N` kimenetéből kiolvasni a veszteséget és az RTT statisztikát (Linux és Windows kimenetre is).
   3. Timeout esetén `status="offline"` és `error` üzenet, kivétel nélkül.
   4. `config.yaml` ping szakasz: `count`, `timeout_sec`.
   5. CLI: `python -m nexora ping <ip> [--count N]` szép összefoglalóval.
7. **Fájlok:** `src/nexora/diagnostics/ping.py`, `src/nexora/config.py`, `src/nexora/__main__.py`.
8. **Kézzelfogható eredmény:** egy mérés kiírja: sent, received, loss %, min/avg/max RTT.
9. **Hogyan ellenőrizd?** `127.0.0.1` → 0% loss és RTT; `192.0.2.1` → 100% loss, timeout ≤ 2 s; üres/hibás bemenet → hibaüzenet.
10. **Becsült idő:** 45 perc.
11. **Elfogadási kritérium:** mindhárom esetben helyes az eredmény; a mérés hálózati hiba esetén sem dob kezeletlen kivételt.

## W3S2 – DNS diagnosztika (45 perc)

1. **Feladat neve:** `diagnostics/dns.py` dnspythonnal.
2. **Pontos cél:** domain → IP feloldás, válaszidő mérése, DNS szerver választható, hibák osztályozása.
3. **Elméleti háttér:** DNS feloldás folyamata, rekurzív névszerver, A rekord, NXDOMAIN, timeout.
4. **Mit kell megtanulnod?** `dnspython` (`dns.resolver.Resolver`), kivételtípusok (`NXDOMAIN`, `NoNameservers`, `LifetimeTimeout`), `time.perf_counter()`.
5. **Technológiák:** Python, dnspython.
6. **Végrehajtási lépések:**
   1. `pip install dnspython`, felvenni a `requirements.txt`-be.
   2. `DnsResult` dataclass (`domain`, `success`, `resolved_ips`, `server`, `response_time_ms`, `error_code`, `error_message`).
   3. `resolve_domain(domain, server=None, timeout=2.0)` implementálása; konfigurált szerver használata (pl. `config.yaml` → `dns.server`), ha nincs, a rendszer szerver.
   4. Domain validáció (SEC-10): üres vagy érvénytelen domain → hiba, nem lekérdezés.
   5. CLI: `python -m nexora dns <domain> [--server IP]`.
   6. Teszteld érvényes domainnel és nem létezővel (pl. `nonexistent.invalid`).
7. **Fájlok:** `src/nexora/diagnostics/dns.py`, `src/nexora/__main__.py`, `config/config.example.yaml`.
8. **Kézzelfogható eredmény:** érvényes domain → IP-k és válaszidő; hibás domain → `NXDOMAIN` és `success=False`.
9. **Hogyan ellenőrizd?** `example.com` → IP és ms; `nonexistent.invalid` → hiba; elérhetetlen szerver megadása → timeout hiba, nem összeomlás.
10. **Becsült idő:** 45 perc.
11. **Elfogadási kritérium:** a függvény minden esetben `DnsResult`-ot ad vissza; a válaszidő ms-ban mérve; a hiba kódja és üzenete kitöltött.

## W3S3 – Portellenőrzés és egységes CLI (60 perc)

1. **Feladat neve:** `diagnostics/ports.py` és a diagnosztikai CLI összefogása.
2. **Pontos cél:** kiválasztott portok TCP kapcsolattal történő ellenőrzése, ismert szolgáltatásnevek, eredmények egységes megjelenítése.
3. **Elméleti háttér:** TCP three-way handshake, nyitott/zárt/szűrt port, TCP connect scan, szolgáltatás-port megfeleltetés.
4. **Mit kell megtanulnod?** `socket.socket`, `connect_ex`, timeout, porttartomány korlátok, félgyors (concurrent) portvizsgálat.
5. **Technológiák:** Python `socket`, `concurrent.futures`.
6. **Végrehajtási lépések:**
   1. `SERVICES` szótár (22: SSH, 53: DNS, 80: HTTP, 443: HTTPS, 445: SMB, 3389: RDP stb. – a `docs/06_DATABASE.md` nem tárolja, kódból jön).
   2. `check_port(host, port, timeout=0.5)` → `PortResult` (`port`, `state` = open/closed/filtered, `service`).
   3. `scan_ports(host, ports, max_ports=64)` – SEC-04: portszám-korlát, csak konfigurált célokra.
   4. CLI: `python -m nexora ports <ip> --range 1-1024` (a tartományt levágja a konfigurált maximumra).
   5. A `config.yaml` `ports.allowed_targets` ellenőrzése: nem engedélyezett cél esetén a parancs megtagadja a futtatást.
   6. `python -m nexora --help` áttekintése, alparancsok összefoglalása.
7. **Fájlok:** `src/nexora/diagnostics/ports.py`, `src/nexora/__main__.py`, `config/config.example.yaml`.
8. **Kézzelfogható eredmény:** a saját gépen (engedélyezett célként) a nyitott portok listája szolgáltatásnévvel.
9. **Hogyan ellenőrizd?** indíts egy egyszerű lokális szervert (pl. `python -m http.server 8000`), és a scan jelezze a 8000-es portot; nem engedélyezett IP-re a parancs elutasít.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a portszám-korlát és a célengedély mindig érvényesül; a scan nem tart tovább a beállított időkorlátnál.

**M3 mérföldkő:** a diagnosztika modulok (ping, dns, ports) működnek és CLI-ból elérhetők, commitolva.

---

# 4. hét – Monitorozás és adatbázis

**Heti cél:** SQLite adatbázis, mérések és eszközök tárolása, folyamatos monitorozó folyamat.
**Mérföldkő (M4):** a monitor folyamat beállított időközönként mér, és az eredmények az SQLite-ban vannak.

## W4S1 – SQLite alapok és séma (60 perc)

1. **Feladat neve:** adatbázis-séma létrehozása és migrációs alap.
2. **Pontos cél:** az adatbázis fájl és a táblák létrejönnek a `docs/06_DATABASE.md` szerint.
3. **Elméleti háttér:** relációs adatbázis, tábla, kulcs, idegen kulcs, index, tranzakció, SQL DDL.
4. **Mit kell megtanulnod?** `sqlite3` csatlakozás, `execute`, `executemany`, `commit`, `CREATE TABLE`, `PRAGMA foreign_keys`, `schema_version`.
5. **Technológiák:** SQLite, Python `sqlite3`.
6. **Végrehajtási lépések:**
   1. Olvasd el a `docs/06_DATABASE.md` táblaterveit.
   2. `src/nexora/storage/schema.sql` – CREATE TABLE utasítások (devices, measurements, port_checks, dns_checks, alerts, alert_rules, events, status_changes, reports, schema_version).
   3. `src/nexora/storage/db.py`: `get_connection(path)`, `init_db(path)` (futtatja a sémát, ha az adatbázis új), `PRAGMA foreign_keys = ON`.
   4. `schema_version` kezelés: 1. verzió bejegyzése.
   5. `scripts/db_init.py` vagy `python -m nexora db init` – létrehozza a `data/nexora.db` fájlt.
7. **Fájlok:** `src/nexora/storage/schema.sql`, `src/nexora/storage/db.py`, `src/nexora/storage/__init__.py`, `src/nexora/__main__.py`.
8. **Kézzelfogható eredmény:** `data/nexora.db` létrejön, benne az összes tábla.
9. **Hogyan ellenőrizd?** `sqlite3 data/nexora.db ".tables"` és `.schema devices`; futtasd kétszer az init-et → hiba nélkül újrafuttatható.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a séma megegyezik a `docs/06_DATABASE.md`-vel; az init idempotens; a `data/` mappában lévő `.db` nincs a gitben.

## W4S2 – Adatelérési réteg (Repository-k) és tesztek (60 perc)

1. **Feladat neve:** `DeviceRepository` és `MeasurementRepository` + első pytest tesztek.
2. **Pontos cél:** eszközök és mérések mentése, lekérdezése tiszta függvényekkel, tesztekkel.
3. **Elméleti háttér:** repository minta (az SQL egy helyen van), paraméterezett SQL (SQL injection elleni védelem), teszt adatbázis memóriában.
4. **Mit kell megtanulnod?** `sqlite3.Row`, paraméterezett lekérdezés (`?`), `:memory:` adatbázis teszthez, pytest `tmp_path` fixture.
5. **Technológiák:** Python, sqlite3, pytest.
6. **Végrehajtási lépések:**
   1. `src/nexora/storage/devices.py`: `upsert_device`, `get_by_ip`, `get_by_mac`, `list_devices`, `set_status`.
   2. `src/nexora/storage/measurements.py`: `add_measurement`, `get_latest_for_device`, `get_history(device_id, since, until)`, `get_average_rtt`.
   3. `python -m nexora db init` után a felderítés eredményének mentése: `discover --save`.
   4. `tests/conftest.py`: `db_connection` fixture memória-adatbázissal; `tests/unit/test_storage_devices.py`, `tests/unit/test_storage_measurements.py`.
   5. Futtasd: `pytest -q`.
7. **Fájlok:** `src/nexora/storage/devices.py`, `src/nexora/storage/measurements.py`, `tests/conftest.py`, `tests/unit/test_storage_devices.py`, `tests/unit/test_storage_measurements.py`.
8. **Kézzelfogható eredmény:** legalább 6–8 zöld unit teszt; a felderített eszközök bekerülnek a `devices` táblába.
9. **Hogyan ellenőrizd?** `pytest -q` zöld; `sqlite3 data/nexora.db "SELECT ip, mac, hostname FROM devices;"` mutatja az eszközöket.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** minden SQL paraméterezett; a tesztek memóriában futnak, nem írnak a valódi adatbázisba; `pytest` zöld.

## W4S3 – Monitorozó folyamat és eseménynapló (60 perc)

1. **Feladat neve:** `monitoring/monitor.py` – időszakos mérés és naplózás.
2. **Pontos cél:** egy folyamatban futó ciklus, amely a beállított intervallumban pingel, ment, állapotváltozást és eseményt rögzít.
3. **Elméleti háttér:** aszinkron ciklus (`asyncio`), időzítés, állapotváltozás észlelése, eseménynapló, szabályos leállítás (`Ctrl+C`).
4. **Mit kell megtanulnod?** `asyncio.sleep`, `signal`/`KeyboardInterrupt` kezelés, `logging` beállítása (fájl + konzol, rotáció), különbség mérés és állapot között.
5. **Technológiák:** Python `asyncio`, `logging`, SQLite modulok.
6. **Végrehajtási lépések:**
   1. `src/nexora/logging_setup.py`: központi naplózó `logs/nexora.log` fájlba és konzolra.
   2. `src/nexora/storage/events.py`: `add_event`, `list_events`; `status_changes` mentése.
   3. `src/nexora/monitoring/monitor.py`: `run_monitor_cycle(conn, config)` – felderítés és/vagy ismert eszközök pingelése, mérés mentése, állapotváltozás → esemény (`status_change`, `device_offline`, `device_online`).
   4. `python -m nexora monitor [--once]`: `--once` egyetlen ciklust futtat (teszteléshez), alapból ismétlődő ciklus a `monitor.interval_sec` szerint.
   5. Ellenőrzés: `--once` futtatás után az adatbázisban van mérés és ennek megfelelő event.
7. **Fájlok:** `src/nexora/logging_setup.py`, `src/nexora/storage/events.py`, `src/nexora/monitoring/monitor.py`, `src/nexora/__main__.py`.
8. **Kézzelfogható eredmény:** a `monitor --once` lefut, mérések és események kerülnek az adatbázisba, a fájlba írt napló keletkezik.
9. **Hogyan ellenőrizd?** `sqlite3 data/nexora.db "SELECT COUNT(*) FROM measurements;"` nő; `Ctrl+C`-re a monitor szépen leáll; a naplóban látszik a ciklus.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a monitor hálózati hiba esetén is folytatja a következő ciklust; minden mérés mentve; az ismételt futtatás nem duplikál eszközöket.

**M4 mérföldkő:** folyamatos monitorozás, adatok SQLite-ban, alap tesztek zöldek, commitolva.

---

# 5. hét – Riasztási rendszer

**Heti cél:** szabályalapú riasztás létrehozása, tárolása és kezelése.
**Mérföldkő (M5):** legalább 4 riasztási szabály működik és unit tesztekkel ellenőrzött.

## W5S1 – Riasztási szabályok és motor alapjai (60 perc)

1. **Feladat neve:** riasztási szabálymodell, offline és magas latency riasztás.
2. **Pontos cél:** a konfigurációból olvasott küszöbértékek szerint riasztás létrehozása és mentése.
3. **Elméleti háttér:** szabálymotor, küszöbérték, állapotgép (riasztás aktív / megoldott), duplikáció megelőzése.
4. **Mit kell megtanulnod?** szabályleíró struktúra (pl. `AlertRule` dataclass), feltétel kiértékelés, `alert_rules` és `alerts` tábla használata.
5. **Technológiák:** Python, SQLite táblák, PyYAML konfiguráció.
6. **Végrehajtási lépések:**
   1. `src/nexora/alerts/rules.py`: `AlertRule` (típus, küszöb, aktív flag, súlyosság); alapértelmezett szabályok a configból.
   2. `src/nexora/alerts/engine.py`: `evaluate(conn, config)` – offline (pl. 2 egymás utáni sikertelen mérés), magas latency (RTT > `latency_threshold_ms`).
   3. Duplikáció kezelése: ha ugyanarra az eszközre és típusra van aktív, fel nem oldott riasztás, ne hozzunk létre újat; az új értékkel frissüljön az utolsó előfordulás.
   4. Riasztás megoldása: ha a feltétel elmúlik, `resolved_at` kitöltése és esemény.
   5. `alerts` tároló függvények az `src/nexora/alerts/store.py`-ban.
   6. A monitor ciklus hívja az `evaluate`-et minden mérés után.
7. **Fájlok:** `src/nexora/alerts/rules.py`, `src/nexora/alerts/engine.py`, `src/nexora/alerts/store.py`, `src/nexora/monitoring/monitor.py`.
8. **Kézzelfogható eredmény:** egy elérhetetlen eszközre `offline` riasztás jelenik meg az adatbázisban.
9. **Hogyan ellenőrizd?** `--once` futás után `SELECT * FROM alerts;` – a várt típusú, eszközű riasztás ott van, és ismételt futás nem duplikál.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a küszöbérték a configból módosítható és a viselkedést azonnal befolyásolja; duplikált aktív riasztás nem jön létre.

## W5S2 – Új eszköz, DNS hiba, hosszú kimaradás (60 perc)

1. **Feladat neve:** további riasztási típusok megvalósítása.
2. **Pontos cél:** `new_device`, `dns_error`, `long_outage` riasztások és DNS mérések mentése.
3. **Elméleti háttér:** esemény-alapú riasztás, időtartam-alapú riasztás (offline legalább X perc), ismétlődő ellenőrzés.
4. **Mit kell megtanulnod?** időintervallumszámítás SQLite/`datetime`-tal, `is_known` állapotkezelés, események és riasztások kapcsolata.
5. **Technológiák:** Python `datetime`, SQLite, korábbi modulok.
6. **Végrehajtási lépések:**
   1. `new_device`: a felderítés során új MAC/IP (nem ismert) eszköz → `is_known=False` mentés + riasztás (első észleléskor).
   2. DNS mérés a monitor ciklusban (konfigurált domainek, `dns.check_domains`), mentés a `dns_checks` táblába; sikertelen lekérdezés → `dns_error` riasztás.
   3. `long_outage`: ha az eszköz `offline_since` értéke régebbi, mint a `outage_threshold_min` → riasztás.
   4. A DNS hiba és long_outage szabályok configban kapcsolhatók (`alerts.dns_error.enabled`, stb.).
   5. Unit tesztek a szabályokra: `tests/unit/test_alert_rules.py` (határesetek: küszöb alatt/felett).
7. **Fájlok:** `src/nexora/alerts/engine.py`, `src/nexora/monitoring/monitor.py`, `src/nexora/diagnostics/dns.py`, `tests/unit/test_alert_rules.py`.
8. **Kézzelfogható eredmény:** új eszköz megjelenésére, DNS hibára és hosszú offline állapotra is keletkezik riasztás.
9. **Hogyan ellenőrizd?** unit tesztek + manuális: nem létező domaint beírva a configba, majd monitor `--once` → `dns_error` riasztás; új MAC a felderítésben → `new_device`.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** mind a 4 riasztási típus (offline, high_latency, new_device, dns_error) + long_outage legalább egyszer létrejött tesztben; határeseteket a tesztek lefedik.

## W5S3 – Riasztáskezelés és eseménynapló bővítése (45 perc)

1. **Feladat neve:** riasztások visszaigazolása, megoldása és lekérdezése, esemény-napló.
2. **Pontos cél:** riasztások állapotának kezelése (aktív / acknowledged / resolved) API-ra előkészítve.
3. **Elméleti háttér:** riasztás életciklusa, naplózás rendszere, lekérdezés szűrőkkel.
4. **Mit kell megtanulnod?** állapotátmenetek szabályai, `UPDATE` SQL, egyszerű statisztikai lekérdezés (`GROUP BY`).
5. **Technológiák:** SQLite, Python.
6. **Végrehajtási lépések:**
   1. `store.py`: `acknowledge_alert(id)`, `resolve_alert(id)`, `list_alerts(active_only, severity, since)`.
   2. Érvénytelen állapotátmenet (pl. már megoldott riasztás visszaigazolása) → hibaüzenet, nem néma hiba.
   3. `events` tábla bővítése az új eseménytípusokkal (alert_created, alert_resolved, dns_error).
   4. Egyszerű CLI: `python -m nexora alerts [--active]`.
   5. Dokumentáld a riasztási típusokat és súlyosságokat (`docs/05_ARCHITECTURE.md` 5. fejezet).
7. **Fájlok:** `src/nexora/alerts/store.py`, `src/nexora/cli` (a `__main__.py` alparancsai), `docs/05_ARCHITECTURE.md`.
8. **Kézzelfogható eredmény:** a riasztások CLI-ből listázhatók, visszaigazolhatók; az eseménynapló tartalmazza a riasztások létrejöttét és megoldását.
9. **Hogyan ellenőrizd?** hozz létre egy riasztást, igazold vissza, oldd meg; listázd aktív és összes szűrővel.
10. **Becsült idő:** 45 perc.
11. **Elfogadási kritérium:** a riasztás életciklusa helyesen működik, az érvénytelen átmenetek hibát adnak.

**M5 mérföldkő:** riasztási motor, 5 riasztási típus, kezelés és tesztek kész; commitolva.

---

# 6. hét – Webes dashboard

**Heti cél:** REST API FastAPI-val és reszponzív dashboard.
**Mérföldkő (M6):** a dashboard elindul, adatokat jelenít meg, és a `/docs` API oldal elérhető.

## W6S1 – FastAPI alap és adat API (60 perc)

1. **Feladat neve:** FastAPI alkalmazás és a fő REST végpontok.
2. **Pontos cél:** a dashboard által igényelt adatok JSON API-n keresztül elérhetők.
3. **Elméleti háttér:** REST API alapelvei, HTTP metódusok, státuszkódok, JSON séma, Pydantic modell.
4. **Mit kell megtanulnod?** FastAPI útvonalak (`@app.get`), `Depends` függőség injektálás (DB), Pydantic `BaseModel`, automatikus `/docs`, `TestClient`.
5. **Technológiák:** FastAPI, Uvicorn, Pydantic, pytest.
6. **Végrehajtási lépések:**
   1. `pip install fastapi "uvicorn[standard]" httpx pytest-asyncio`.
   2. `src/nexora/web/app.py`: `create_app(config)` gyári függvény (tesztelhetőséghez), DB kapcsolat dependencyként.
   3. Végpontok: `GET /api/health`, `GET /api/summary` (aktív/offline szám, riasztások száma), `GET /api/devices`, `GET /api/devices/{ip}`, `GET /api/devices/{ip}/measurements?hours=24`.
   4. Pydantic válaszmodellek (`src/nexora/web/schemas.py`).
   5. `python -m nexora web [--host 127.0.0.1 --port 8000]` indítás (SEC-07: alapból localhost).
   6. API tesztek `tests/integration/test_api.py` (TestClient + teszt DB).
7. **Fájlok:** `src/nexora/web/__init__.py`, `src/nexora/web/app.py`, `src/nexora/web/schemas.py`, `src/nexora/web/api.py`, `tests/integration/test_api.py`.
8. **Kézzelfogható eredmény:** `http://127.0.0.1:8000/api/devices` JSON listát ad; `/docs` megnyílik.
9. **Hogyan ellenőrizd?** böngésző + `pytest tests/integration/test_api.py -q`; nem létező IP → 404.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** az API végpontok a valós adatbázisból adnak helyes adatot; az integrációs teszt zöld; a szerver alapból csak `127.0.0.1`-re figyel.

## W6S2 – Dashboard alap: HTML, CSS, statisztikák (60 perc)

1. **Feladat neve:** dashboard oldal és statisztikai kártyák.
2. **Pontos cél:** a dashboard betölti a `/api/summary` adatait és szép, reszponzív kártyákon megjeleníti.
3. **Elméleti háttér:** HTML szemantika, CSS Grid/Flexbox, `fetch` API, DOM manipuláció, reszponzivitás (media query).
4. **Mit kell megtanulnod?** statikus fájlok kiszolgálása FastAPI-ból (`StaticFiles`), `fetch`, aszinkron JavaScript (`async/await`), CSS változók.
5. **Technológiák:** HTML5, CSS3, vanilla JavaScript, FastAPI `StaticFiles`.
6. **Végrehajtási lépések:**
   1. `src/nexora/web/templates/index.html` + `static/css/style.css` + `static/js/app.js`.
   2. A FastAPI `GET /` adjon vissza HTML oldalt, a `/static` mappa `StaticFiles` mounttal legyen kiszolgálva.
   3. Kártyák: Aktív eszközök, Offline eszközök, Aktív riasztások, Átlagos RTT.
   4. `app.js`: `loadSummary()` – `fetch('/api/summary')`, DOM frissítés, betöltés alatt állapot jelzése, hiba esetén hibaüzenet a felületen.
   5. Reszponzív grid: 4 oszlop széles kijelzőn, 2 közepesen, 1 mobilon.
   6. Alap színvilág és tipográfia (világos/sötét később).
7. **Fájlok:** `src/nexora/web/templates/index.html`, `src/nexora/web/static/css/style.css`, `src/nexora/web/static/js/app.js`, `src/nexora/web/app.py`.
8. **Kézzelfogható eredmény:** a dashboardon a kártyák a valós számokat mutatják, mobilon egy oszlopba rendeződnek.
9. **Hogyan ellenőrzd?** böngészőben `http://127.0.0.1:8000/`; állítsd le az API-t → a felület hibaüzenetet mutat, nem fagy le.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** az adatok egyeznek az API válaszával; 360 px és 1400 px szélességen is használható.

## W6S3 – Eszközlista, riasztások, grafikonok, topológia helye (60 perc)

1. **Feladat neve:** a dashboard teljes tartalmi részei (topológia nélkül).
2. **Pontos cél:** eszközlista, riasztáslista, latency grafikon, időszakos automatikus frissítés.
3. **Elméleti háttér:** táblázatos megjelenítés, Chart.js alapok, időzített frissítés (`setInterval`), szűrés a kliensen.
4. **Mit kell megtanulnod?** Chart.js vonalgrafikon, táblázat generálása JS-ből, XSS-védelem (`textContent`, nem `innerHTML` felhasználói adattal), szűrők.
5. **Technológiák:** JavaScript, Chart.js (helyi fájl a repóban), FastAPI végpontok.
6. **Végrehajtási lépések:**
   1. `GET /api/alerts?active=true` végpont + riasztáslista a dashboardon (súlyosság színe: piros/narancs/sárga).
   2. Eszköztábla: IP, MAC, hostnév, állapot, utolsó RTT, utolsó mérés ideje; ismeretlen adat jelölése (`—` / „ismeretlen”).
   3. Latency grafikon: a kiválasztott eszköz utolsó 24 órájának RTT-je (Chart.js, helyi `static/js/vendor/chart.umd.js`).
   4. Automatikus frissítés 30 mp-ként; kattintásra eszköz részletei / grafikon.
   5. A topológia szekció helye és a hozzá tartozó `GET /api/topology` végpont váza (a rajz a 7. héten készül).
   6. API teszt: `/api/alerts` és `/api/topology` válaszforma.
7. **Fájlok:** `src/nexora/web/static/js/app.js`, `src/nexora/web/static/js/vendor/chart.umd.js`, `src/nexora/web/templates/index.html`, `src/nexora/web/api.py`, `src/nexora/web/schemas.py`, `tests/integration/test_api.py`.
8. **Kézzelfogható eredmény:** a dashboardon látszik az eszközlista, a riasztások és egy valódi latency grafikon.
9. **Hogyan ellenőrzd?** böngészőben nézd meg 360 px és 1400 px szélességen; az új mérés 30 mp-en belül megjelenik; hálózat nélküli API hibánál a saját hálózati hibád látható.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** minden adat a REST API-ból jön (nincs beégetett adat a HTML-ben); a felület felhasználói adatot `textContent`-tel jelenít meg.

**M6 mérföldkő:** a dashboard böngészőből működik, adatokat és riasztásokat jelenít meg; commitolva.

---

# 7. hét – Topológia és riportkészítés

**Heti cél:** topológiai nézet, napi/heti riportok CSV és PDF exporttal.
**Mérföldkő (M7):** a topológia megjelenik a dashboardon (ismert/feltételezett megkülönböztetve), és letölthető a napi/heti CSV és PDF riport.

## W7S1 – Topológiai modell és SVG rajz (60 perc)

1. **Feladat neve:** topológia modell és interaktív SVG nézet.
2. **Pontos cél:** eszközcsomópontok és megbízható alapú kapcsolatok rajzolása, a feltételezett kapcsolatok megkülönböztetése.
3. **Elméleti háttér:** gráf (csomópont, él), szomszédsági kapcsolat ARP alapján, topológiai elrendezés, bizonyított vs. feltételezett kapcsolat.
4. **Mit kell megtanulnod?** gráf adatszerkezet, egyszerű sugárirányú elrendezés, SVG elemek létrehozása JS-ből, szaggatott vonal (`stroke-dasharray`).
5. **Technológiák:** Python modell, vanílla JavaScript, SVG.
6. **Végrehajtási lépések:**
   1. `src/nexora/topology/model.py`: kategória (router/switch/client/server/other) heurisztikával, de ismeretlen kategória = `other`, nem kitalált; a kategória forrása jelölve (`inferred`/`unknown`).
   2. Kapcsolat szabály: „ismert” él csak akkor, ha az ARP tábla megfigyelte a közvetlen szomszédságot (pl. a gép és az eszköz között), vagy konfigurált „gateway → ismert alhálózat” kapcsolat. Feltételezett él = szaggatott, magyarázó címkével („feltételezett / nem bizonyított”).
   3. Tilos él IP-cím hasonlóság alapján.
   4. `GET /api/topology` → `{nodes: [...], links: [{source, target, type: "known"|"assumed", reason}]}`.
   5. `static/js/topology.js`: SVG rajz, csomópont ikon/szín kategória szerint, él stílus típus szerint, hover tooltip; a dashboardon megjelenítés.
   6. Legalább egy unit teszt a modellre: `tests/unit/test_topology.py`.
7. **Fájlok:** `src/nexora/topology/model.py`, `src/nexora/topology/__init__.py`, `src/nexora/web/api.py`, `src/nexora/web/static/js/topology.js`, `tests/unit/test_topology.py`.
8. **Kézzelfogható eredmény:** a dashboardon a saját géped, a router és a többi eszköz mint csomópont megjelenik; a kapcsolatok jelölése egyértelmű.
9. **Hogyan ellenőrzd?** ellenőrizd a `/api/topology` JSON-t; két azonos IP-előtagú, kapcsolat nélküli eszköz között nem jelenik meg él.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a rajz az API adatából épül fel; a feltételezett kapcsolat vizuálisan és szövegesen is jelölt; nincs IP-alapú hamis kapcsolat.

## W7S2 – Riport logika és CSV export (60 perc)

1. **Feladat neve:** napi és heti riport számítások + CSV export + API.
2. **Pontos cél:** riport adatok összeállítása (eszközállapot, kimaradások, átlag RTT, riasztások) és CSV letöltés.
3. **Elméleti háttér:** időszak kezelés (nap/hét határok), aggregáció SQL-ben, CSV formátum, fejléc, URL letöltés.
4. **Mit kell megtanulnod?** `datetime` és időzóna-tudatos időpontok, `csv.writer`, FastAPI `StreamingResponse` / `Response` letöltési fejléccel, fájlnevek.
5. **Technológiák:** Python `csv`, `datetime`, FastAPI, SQLite.
6. **Végrehajtási lépések:**
   1. `src/nexora/reports/queries.py`: `build_report(conn, period_start, period_end)` → összesítő adatok: eszközök állapota, kimaradások listája (offline időszakok), átlagos RTT eszközönként, riasztások összesítve típus/súlyosság szerint.
   2. `src/nexora/reports/csv_export.py`: `export_report_csv(report) -> str` – több szekció vagy több CSV fájl (legalább heti/napi fő fájl).
   3. `src/nexora/reports/service.py`: `generate_report(conn, kind="daily"|"weekly", date=None)` – mentés a `reports/` mappába (`nexora_daily_YYYY-MM-DD.csv`) és `reports` tábla bejegyzés.
   4. API: `GET /api/reports?kind=daily&date=...`, `GET /api/reports/{id}/download` (CSV).
   5. CLI: `python -m nexora report --kind weekly`.
   6. Teszt: `tests/unit/test_reports.py` – ismert adatokból számított átlag és összesítő ellenőrzése.
7. **Fájlok:** `src/nexora/reports/queries.py`, `src/nexora/reports/csv_export.py`, `src/nexora/reports/service.py`, `src/nexora/web/api.py`, `tests/unit/test_reports.py`.
8. **Kézzelfogható eredmény:** a `reports/` mappában keletkezik a CSV, Excelben megnyitható, a számok egyeznek az adatbázissal.
9. **Hogyan ellenőrizd?** generáld le napra és hétre; nyisd meg a CSV-t; hasonlítsd össze egy SQL lekérdezéssel az átlagos RTT-t.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a riport minden előírt adatot tartalmaz (FR-34); a CSV fejléc helyes, a generált riport nincs a gitben.

## W7S3 – PDF riport és letöltés a dashboardról (60 perc)

1. **Feladat neve:** PDF riport reportlabbal és grafikonnal, felületi letöltés.
2. **Pontos cél:** a riport PDF formátumban is elkészüljön, a dashboardon letölthető legyen.
3. **Elméleti háttér:** PDF dokumentum felépítése, táblázat, kép beágyazása, matplotlib ábra mentése memóriába.
4. **Mit kell megtanulnod?** reportlab Platypus (`SimpleDocTemplate`, `Table`, `Paragraph`), matplotlib `Figure` mentése `BytesIO`-ba, FastAPI `FileResponse`/`Response` PDF fejléccel.
5. **Technológiák:** reportlab, matplotlib, FastAPI.
6. **Végrehajtási lépések:**
   1. `pip install reportlab matplotlib`; felvenni a `requirements.txt`-be.
   2. `src/nexora/reports/pdf_export.py`: fejléc (NeXora, időszak), összesítő táblázat, eszközállapot tábla, kimaradások, riasztások, egyszerű matplotlib grafikon (átlag RTT eszközönként).
   3. API: `GET /api/reports/{id}/download?format=pdf` – formátum paraméter (csv/pdf).
   4. Dashboard: „Riport készítése” gomb + letöltési linkek a napi/heti CSV/PDF-hez.
   5. Teszt: a PDF generálás hibamentesen lefut és nem üres (`len(bytes) > 0`), tartalom teszt szövegkivonás nélkül (vagy `pdf` fejléc ellenőrzés `%PDF`).
7. **Fájlok:** `src/nexora/reports/pdf_export.py`, `src/nexora/reports/service.py`, `src/nexora/web/api.py`, `src/nexora/web/static/js/app.js`.
8. **Kézzelfogható eredmény:** letölthető a napi és heti PDF a dashboardról, megnyílik a PDF-olvasóban, a grafikon rajta van.
9. **Hogyan ellenőrizd?** generálj PDF-et kézzel és a felületről; ellenőrizd magyar ékezetes karakterek megjelenését (fontválasztás: DejaVu Sans, ha kell).
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a PDF tartalmazza az összes riport szekciót; magyar karakterek helyesen jelennek meg; a letöltés működik a felületről.

**M7 mérföldkő:** topológia és CSV/PDF riportok működnek; commitolva.

---

# 8. hét – Tesztelés és véglegesítés

**Heti cél:** tesztek bővítése, hibajavítás, biztonsági ellenőrzés, dokumentáció és kiadás.
**Mérföldkő (M8):** v1.0 kiadás GitHubon, teljes dokumentációval és portfólió anyaggal.

## W8S1 – Egység- és integrációs tesztek bővítése (60 perc)

1. **Feladat neve:** tesztlefedettség növelése a `docs/07_TEST_PLAN.md` alapján.
2. **Pontos cél:** a kulcsmodulok (ping, dns, ports, discovery, storage, alerts, reports, api) teszttel lefedve, külső hívások mockolva.
3. **Elméleti háttér:** unit vs. integrációs teszt, test double (mock, monkeypatch), determinisztikus tesztek (hálózat nélkül).
4. **Mit kell megtanulnod?** `unittest.mock.patch`, `monkeypatch`, pytest fixture-ök, `tmp_path`, `pytest.mark.asyncio`.
5. **Technológiák:** pytest, pytest-asyncio, unittest.mock.
6. **Végrehajtási lépések:**
   1. Ping teszt: mockolt `subprocess.run` kimenet → RTT/loss parse helyes.
   2. DNS teszt: mockolt resolver kivételek (`NXDOMAIN`, timeout).
   3. Port teszt: mockolt socket `connect_ex` eredmények.
   4. API integrációs tesztek: minden végpont, 404 esetek, hibás query paraméterek.
   5. Monitor ciklus teszt: egy ciklus teszt DB-n, mockolt pinggel → mérés + event létrejött.
   6. Futtasd: `pytest -q`; jegyezd fel az eredményt a `docs/10_PROGRESS.md`-be.
7. **Fájlok:** `tests/unit/test_ping.py`, `test_dns.py`, `test_ports.py`, `test_alert_rules.py`, `test_reports.py`, `test_topology.py`, `tests/integration/test_api.py`, `test_monitor_cycle.py`.
8. **Kézzelfogható eredmény:** legalább 25–35 zöld teszt, a tesztterv kulcs tesztesetei lefedve.
9. **Hogyan ellenőrizd?** `pytest -q` mind zöld; a tesztek futása nem igényel internetet (kivéve külön jelölt, opcionális manuális tesztek).
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a `07_TEST_PLAN.md` automatizálható tesztesetei mind lefedettek vagy indoklással manuálisként jelöltek; 0 failing teszt.

## W8S2 – Hibajavítás és biztonsági ellenőrzés (60 perc)

1. **Feladat neve:** hibák javítása, biztonsági és kódellenőrzés.
2. **Pontos cél:** ismert hibák javítása, a SEC követelmények ellenőrzése, kód tisztítása.
3. **Elméleti háttér:** hibajegy-kezelés, kódátvizsgálás, biztonsági checklist, input validáció.
4. **Mit kell megtanulnod?** rendszeres önellenőrzés, hibás bemenetek kezelése, SQL injection elleni védelem (paraméterezett lekérdezés), XSS (textContent).
5. **Technológiák:** Python, Git, böngésző fejlesztői eszközök.
6. **Végrehajtási lépések:**
   1. Nyisd meg a `docs/03_TASKS.md` nyitott hibáit, javítsd sorban; minden javítás külön commit.
   2. Biztonsági checklist: SEC-01 – SEC-10 ellenőrzése (konfig, kód, `.gitignore`, API bind).
   3. Hibás bemenetek kézi tesztje: rossz IP, rossz CIDR, túl nagy porttartomány, rossz domain, nem engedélyezett cél.
   4. `git status` és `git ls-files` átvizsgálása: nincs titok, adatbázis, napló, riport.
   5. Code review saját magadon: elnevezések, docstringek, halott kód törlése.
7. **Fájlok:** javított forrásfájlok, `docs/10_PROGRESS.md`.
8. **Kézzelfogható eredmény:** minden ismert hiba javítva, a bent maradó ismert korlátok dokumentálva.
9. **Hogyan ellenőrizd?** `pytest -q` zöld a javítások után is; a hibás bemenetek nem omlasztják a programot; `git ls-files` tiszta.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** 0 ismert kritikus hiba; minden SEC követelmény teljesült vagy dokumentált eltéréssel.

## W8S3 – Dokumentáció véglegesítése és v1.0 kiadás (60 perc)

1. **Feladat neve:** README, képernyőképek, CHANGELOG, release és portfólió anyag.
2. **Pontos cél:** a repó bemutatható legyen állásinterjún.
3. **Elméleti háttér:** a README mint portfólió-eszköz, release és tag fogalma (Git), személyes adatok kitakarása.
4. **Mit kell megtanulnod?** `git tag`, GitHub Release létrehozása, képernyőképek készítése és elhelyezése, changelog vezetése.
5. **Technológiák:** Git, GitHub, böngésző.
6. **Végrehajtási lépések:**
   1. `README.md`: projektleírás, funkciólista, architektúraábra, telepítés, használati példák, képernyőképek (`docs/images/`), tesztelési eredmények, jövőbeli tervek.
   2. Képernyőképek: dashboard, topológia, riport (személyes adatokat kitakarni, vagy tesztlab adatokkal készíteni).
   3. Frissítsd: `docs/09_CHANGELOG.md` (v1.0.0), `docs/10_PROGRESS.md` (befejezve), `docs/12_USER_MANUAL.md` (végleges használat).
   4. `git tag -a v1.0.0 -m "NeXora v1.0.0"` és `git push --tags`.
   5. GitHubon Release létrehozása a v1.0.0 taghez, rövid leírással.
   6. Ellenőrizd a repó oldalát: README olvasható, a docs mappa linkjei működnek.
7. **Fájlok:** `README.md`, `docs/09_CHANGELOG.md`, `docs/10_PROGRESS.md`, `docs/12_USER_MANUAL.md`, `docs/images/*`.
8. **Kézzelfogható eredmény:** publikus, bemutatható GitHub repó v1.0.0 kiadással.
9. **Hogyan ellenőrizd?** nyisd meg a repót kijelentkezve / inkognitó ablakban; minden link működik; a README alapján a telepítési lépések végigvihetők.
10. **Becsült idő:** 60 perc.
11. **Elfogadási kritérium:** a repó nyilvános és rendezett, nincs érzékeny adat; a v1.0.0 release és tag létezik; a portfólió leírás elkészült.

**M8 mérföldkő:** NeXora v1.0.0 kiadva, dokumentáció és portfólió kész. A projekt alapverziója befejezve.
