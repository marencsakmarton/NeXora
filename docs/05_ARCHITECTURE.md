# 05 – Architektúra (Architecture)

## 1. Rendszerfelépítés áttekintése

A NeXora **rétegzett, moduláris** felépítésű. Két fő futó folyamat van:

1. **Monitor folyamat** (`python -m nexora monitor`): időszakos mérések, felderítés, riasztás-kiértékelés, adatbázisba írás.
2. **Web folyamat** (`python -m nexora web`): FastAPI szerver, amely az adatbázist olvassa és REST API + dashboard felületet szolgál ki.

A két folyamat az **SQLite adatbázison** keresztül kommunikál. Így a monitor a webes felület nélkül is fut, és a web újraindítása nem szakítja meg a méréseket.

```mermaid
flowchart TB
    subgraph CLI["Parancssor (python -m nexora)"]
        C1[discover]
        C2[ping / dns / ports]
        C3[monitor]
        C4[report]
        C5[web]
    end

    subgraph CORE["Üzleti logika (src/nexora)"]
        DISC[discovery\nping sweep, ARP, hostname]
        DIAG[diagnostics\nping, dns, ports]
        NET[network\nCIDR validáció]
        MOD[models\nDevice, eredmények]
        MON[monitoring\nciklus, ütemezés]
        ALERT[alerts\nszabálymotor, tárolás]
        TOPO[topology\nmodell, kapcsolatok]
        REP[reports\nriport, CSV, PDF]
    end

    subgraph DATA["Adatréteg"]
        STORE[storage\nrepositories, SQL]
        DB[(SQLite\ndata/nexora.db)]
    end

    subgraph WEB["Web (FastAPI)"]
        API[REST API\n/api/*]
        STATIC[statikus fájlok\nHTML, CSS, JS, SVG]
    end

    CFG[config/config.yaml] --> NET
    CFG --> MON
    CFG --> ALERT
    CFG --> API

    C1 --> DISC
    C2 --> DIAG
    C3 --> MON
    C4 --> REP
    C5 --> API

    NET --> DISC
    NET --> DIAG
    DISC --> MOD
    DIAG --> MOD
    MON --> DISC
    MON --> DIAG
    MON --> ALERT
    MON --> STORE
    ALERT --> STORE
    REP --> STORE
    DISC --> STORE
    DIAG --> STORE
    STORE --> DB

    API --> STORE
    API --> TOPO
    API --> REP
    API --> STATIC
```

## 2. Mappastruktúra és magyarázat

```text
NeXora/
├── README.md                  # Angol nyelvű portfólió README
├── LICENSE                    # Licenc (kiadás előtt: MIT)
├── .gitignore                 # Titkok, DB, naplók, riportok kizárása
├── requirements.txt           # Python függőségek
├── pyproject.toml             # Csomag metaadatok, telepítés (pip install -e .)
├── docs/                      # Magyar dokumentáció (00–14)
│   └── images/                # Képernyőképek a README-hez (8. hét)
├── config/
│   ├── config.example.yaml    # Példakonfiguráció (repóba kerül)
│   └── config.yaml            # Valódi helyi konfiguráció (gitignore)
├── src/
│   └── nexora/
│       ├── __init__.py        # Verziószám
│       ├── __main__.py        # CLI belépési pont (argparse alparancsok)
│       ├── config.py          # YAML betöltés + validáció
│       ├── logging_setup.py   # Központi naplózás (fájl + konzol)
│       ├── models.py          # Device és közös adatmodellek
│       ├── network.py         # CIDR kezelés, címvalidáció
│       ├── platform_utils.py  # Linux/Windows különbségek (ping kapcsolók)
│       ├── discovery/         # Eszközfelderítés
│       │   ├── scanner.py     #   ping sweep
│       │   ├── arp.py         #   ARP tábla olvasása
│       │   └── hostname.py    #   reverse DNS lekérdezés
│       ├── diagnostics/       # Diagnosztika
│       │   ├── ping.py        #   ICMP ping, RTT, packet loss
│       │   ├── dns.py         #   DNS feloldás, válaszidő
│       │   └── ports.py       #   TCP portellenőrzés, szolgáltatásnevek
│       ├── monitoring/        # Monitorozás
│       │   └── monitor.py     #   ciklus, állapotváltozás, mentés
│       ├── alerts/            # Riasztások
│       │   ├── rules.py       #   szabályok, küszöbök
│       │   ├── engine.py      #   feltétel kiértékelés
│       │   └── store.py       #   riasztások mentése, életciklus
│       ├── storage/           # Adatréteg
│       │   ├── schema.sql     #   SQLite DDL
│       │   ├── db.py          #   csatlakozás, init, migráció
│       │   ├── devices.py     #   device repository
│       │   ├── measurements.py#   mérés repository
│       │   ├── events.py      #   esemény és állapotváltozás repository
│       │   └── alerts.py      #   riasztás lekérdezések
│       ├── topology/          # Topológia
│       │   └── model.py       #   gráf, kapcsolatok, kategóriák
│       ├── reports/           # Riportok
│       │   ├── queries.py     #   aggregációk SQL-ben
│       │   ├── csv_export.py  #   CSV export
│       │   ├── pdf_export.py  #   PDF export (reportlab, matplotlib)
│       │   └── service.py     #   riport generálás, mentés
│       └── web/               # Webes felület
│           ├── app.py         #   FastAPI app factory, static mount
│           ├── api.py         #   REST végpontok
│           ├── schemas.py     #   Pydantic válaszmodellek
│           ├── templates/
│           │   └── index.html #   Dashboard HTML
│           └── static/
│               ├── css/style.css
│               └── js/
│                   ├── app.js
│                   ├── topology.js
│                   └── vendor/chart.umd.js
├── tests/
│   ├── conftest.py            # Fixture-ök (memória DB, teszt konfig)
│   ├── unit/                  # Egységtesztek (mockolt hálózat)
│   ├── integration/           # API, monitor ciklus, DB
│   └── fixtures/              # Tesztadatok (ping kimenetek stb.)
├── scripts/                   # Segédszkriptek (local_net.sh, db backup stb.)
├── reports/                   # Generált riportok (gitignore, csak .gitkeep)
├── logs/                      # Naplófájlok (gitignore, csak .gitkeep)
└── data/                      # SQLite adatbázis (gitignore, csak .gitkeep)
```

Minden mappa szerepe:
- **docs/** – minden terv és útmutató; a GitHubon a repóban olvasható.
- **config/** – beállítások; a valódi fájl helyi, a példa a repóba kerül.
- **src/nexora/** – minden futó kód; alcsomagonként egy felelősségi kör.
- **tests/** – automatikus tesztek, tükrözve a modulokat.
- **scripts/** – nem a program része, csak segédeszközök (pl. helyi IP kijelzése).
- **reports/, logs/, data/** – futáskor keletkező adatok; gitignore-olva, csak `.gitkeep` van bennük.

## 3. Modulok és felelősségi körök

| Modul | Felelősség | Mit NEM csinál | Bemenet | Kimenet |
|---|---|---|---|---|
| `config.py` | YAML beolvasás, alapértelmezések, validáció | hálózati művelet | fájlútvonal | `Config` objektum |
| `network.py` | CIDR validáció, címek listázása, méretkorlát | pingelés | `Config` | `IPv4Network` lista |
| `platform_utils.py` | OS-specifikus ping/arp kapcsolók | üzleti logika | OS típus | parancs paraméterek |
| `discovery/*` | élő eszközök keresése, MAC/hostnév gyűjtés | adatbázis írás | hálózat | `Device` lista |
| `diagnostics/ping.py` | ping mérés | mentés | célcím | `PingResult` |
| `diagnostics/dns.py` | DNS feloldás mérés | mentés | domain, szerver | `DnsResult` |
| `diagnostics/ports.py` | TCP portellenőrzés | engedélyek kitalálása | cél, portlista | `PortResult` lista |
| `models.py` | egységes adatmodellek (dataclass) | I/O | – | – |
| `storage/*` | minden SQL itt van | hálózat | adat, kapcsolat | rekordok |
| `monitoring/monitor.py` | ciklus vezérlése, állapotváltozás | SQL szintaxis | config, db kapcsolat | mentett mérések, események |
| `alerts/*` | szabályok, kiértékelés, életciklus | mérés | mérés, konfig | riasztások |
| `topology/model.py` | csomópontok, élek, bizonytalanság jelölése | rajzolás | eszközök, ARP | gráf JSON |
| `reports/*` | aggregáció, CSV, PDF | adatgyűjtés | db kapcsolat, időszak | fájlok, adatok |
| `web/*` | HTTP API, statikus fájlok | közvetlen hálózati mérés | HTTP kérés | JSON / HTML |
| `logging_setup.py` | naplózó konfigurálása | napló tartalom eldöntése | – | logger |
| `__main__.py` | CLI alparancsok összekötése | üzleti logika | parancssor | kilépési kód |

**Szabály:** a `storage` modulon kívül más modul nem ír SQL-t. A `diagnostics` és `discovery` modulok nem nyitnak adatbázist; az eredményt visszaadják, a hívást végző (monitor vagy CLI) ment.

## 4. Modulok közötti kommunikáció

- **Sima függvényhívás** a modulok között (nincs eseménybusz, nincs üzenetsor): a projekt méretéhez ez a legegyszerűbb és legátláthatóbb.
- **Adatcsere dataclass objektumokkal** (`Device`, `PingResult`, `DnsResult`, `PortResult`, `Report`).
- **Adatbázis** a folyamatok közötti kapocs (monitor → DB → web).
- **HTTP/JSON** a böngésző és a FastAPI között.
- **Függőség injektálás**: a FastAPI végpontok `Depends`-szel kapnak DB kapcsolatot; így tesztben memória DB-t lehet adni.
- **Külső programok**: `ping`, `ip neigh`/`arp -a` a `subprocess`-en keresztül, mindig argumentumlistával (nem shell stringgel), hogy ne legyen parancsinjektálás.

```mermaid
sequenceDiagram
    participant CLI as python -m nexora monitor
    participant MON as monitoring.monitor
    participant DISC as discovery
    participant DIAG as diagnostics
    participant ALERT as alerts.engine
    participant STORE as storage
    participant DB as SQLite
    participant API as FastAPI
    participant WEB as Dashboard

    CLI->>MON: run_monitor_cycle()
    MON->>DISC: ping_sweep + arp + hostname
    DISC-->>MON: Device lista
    MON->>STORE: upsert_device (known/new)
    MON->>DIAG: ping_host(cél)
    DIAG-->>MON: PingResult
    MON->>STORE: add_measurement, status_changes, events
    MON->>ALERT: evaluate(mérés, config)
    ALERT->>STORE: alerts létrehozás / megoldás
    STORE->>DB: SQL INSERT/UPDATE
    WEB->>API: GET /api/summary, /api/devices, /api/alerts
    API->>STORE: SELECT lekérdezések
    STORE->>DB: SQL SELECT
    DB-->>STORE: sorok
    STORE-->>API: adatok
    API-->>WEB: JSON
```

## 5. Adatáramlás

1. **Felderítés:** ping sweep → élő IP-k → ARP tábla (MAC) → reverse DNS (hostnév) → `Device` objektumok → `devices` tábla (upsert, `first_seen`/`last_seen`).
2. **Mérés:** ismert/engedélyezett eszközök → ping (N csomag) → `measurements` sor (rtt, loss, sent, received) → ha az állapot változott, `status_changes` + `events` sor.
3. **DNS mérés:** konfigurált domainek → `dns` lekérdezés → `dns_checks` sor → hiba esetén riasztás és esemény.
4. **Riasztás:** szabályok kiértékelése a legutóbbi mérésekből → `alerts` sor létrehozása/frissítése/megoldása → `events`.
5. **Web:** böngésző `fetch` → FastAPI → repository → JSON → DOM frissítés.
6. **Riport:** időszak kiválasztása → SQL aggregációk → `reports` tábla sor → CSV/PDF fájl a `reports/` mappában + letöltési link.

## 6. Riasztási típusok és súlyosságok

| Típus | Kiváltó feltétel | Súlyosság | Alap küszöb (konfigurálható) |
|---|---|---|---|
| `offline` | Eszköz egymás után N mérésnél nem válaszol | critical | 2 sikertelen mérés |
| `high_latency` | RTT > küszöb | warning | 150 ms |
| `new_device` | Nem ismert MAC/IP jelenik meg | warning | – |
| `dns_error` | DNS lekérdezés sikertelen | warning | – |
| `long_outage` | Eszköz folyamatosan offline legalább X perc | critical | 10 perc |

Életciklus: `active` → (`acknowledged`) → `resolved`. Aktív riasztásból ugyanarra az eszközre és típusra nem jön létre új bejegyzés (frissül a `last_seen`/érték).

## 7. Konfiguráció szerkezete

```yaml
app:
  version: "1.0.0"
  log_level: "INFO"

database:
  path: "data/nexora.db"

network:
  # Csak saját vagy engedélyezett hálózat!
  allowed_cidrs:
    - "192.168.1.0/24"
  allow_public: false          # alapból tilos publikus tartomány
  max_hosts: 254               # SEC-03: címkorlát
  local_only_default: true     # ha üres a lista, a helyi alhálózatot használja

ping:
  count: 4
  timeout_sec: 1
  interval_sec: 1

ports:
  timeout_sec: 0.5
  max_ports: 64
  default_range: "1-1024"
  allowed_targets:
    - "192.168.1.10"

dns:
  server: null                 # null = rendszer névszerver
  timeout_sec: 2
  check_domains:
    - "example.com"

monitor:
  interval_sec: 60
  discover_each_cycle: true

alerts:
  offline_after_failures: 2
  high_latency_ms: 150
  long_outage_min: 10
  dns_error:
    enabled: true
  new_device:
    enabled: true

web:
  host: "127.0.0.1"            # SEC-07: alapból csak helyi elérés
  port: 8000
```

## 8. Technológiai döntések és indoklások (összefoglaló)

Részletes indoklás: `docs/00_FEASIBILITY_AND_TECH_STACK.md`. A fő elvek:

- **Kevesebb technológia:** egy nyelv (Python), egy adatbázis (SQLite), egy web keretrendszer (FastAPI), nincs frontend build lánc.
- **Tanulható és átlátható:** kézi SQL, egyszerű függvényhívás, nincs rejtett mágia.
- **Biztonságos alapállapot:** localhost bind, explicit engedélyezett tartományok, korlátozott portszám, paraméterezett SQL.
- **Tesztelhetőség:** az üzleti logika hálózat és adatbázis nélkül is hívható; a hálózati hívások mockolhatók.
- **Hordozhatóság:** platformfüggő rész egyetlen modulban (`platform_utils.py`).

## 9. Naplózás és hibakezelés elvei

- A `logging` központi beállítása (`logging_setup.py`): szint konfigból, kimenet fájl (`logs/nexora.log`, rotálva) és konzol.
- Minden hálózati művelet naplózva (SEC-05): cél, művelet, eredmény, időtartam.
- Várható hibák (`TimeoutExpired`, `socket.gaierror`, `NXDOMAIN`, `sqlite3.Error`) kezelve; a CLI érthető üzenetet ír és nem lép ki kezeletlen kivétellel.
- A monitor ciklus egyetlen eszköz hibájától nem áll le: a hibát naplózza, és folytatja a következő eszközt/ciklust.
- A web API hibás bemenetre 4xx státuszt ad értelmes JSON hibaüzenettel.
