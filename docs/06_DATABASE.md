# 06 – Adatbázis-terv (Database)

Az adatbázis **SQLite**, egy fájlban (`data/nexora.db`), a Python standard `sqlite3` moduljával kezelve. Nincs ORM: a tanulási cél az SQL közvetlen használata.

Alapelvek:
- Minden tábla elsődleges kulcsa `INTEGER PRIMARY KEY` (SQLite rowid), ahol ez nem ütközik üzleti azonosítóval.
- Időpontok: **ISO 8601 szöveg UTC-ben** (`YYYY-MM-DDTHH:MM:SSZ`), így szövegként is rendezhető és szűrhető.
- Idegen kulcsok bekapcsolva: `PRAGMA foreign_keys = ON` minden kapcsolatnál.
- Sémaverzió: `schema_version` tábla; migrációk sorszámozott SQL fájlokkal.
- Indexek a gyakori lekérdezésekhez (eszköz + időpont, riasztás aktív állapot).

## 1. ER-diagram

```mermaid
erDiagram
    DEVICES ||--o{ MEASUREMENTS : "meres"
    DEVICES ||--o{ PORT_CHECKS : "portellenorzes"
    DEVICES ||--o{ STATUS_CHANGES : "allapotvaltozas"
    DEVICES ||--o{ ALERTS : "riasztas"
    DEVICES ||--o{ EVENTS : "esemeny"
    ALERT_RULES ||--o{ ALERTS : "szabaly"

    DEVICES {
        INTEGER id PK
        TEXT ip UK
        TEXT mac
        TEXT hostname
        TEXT device_type
        TEXT category_source
        INTEGER is_known
        TEXT status
        TEXT offline_since
        TEXT first_seen
        TEXT last_seen
        TEXT notes
    }
    MEASUREMENTS {
        INTEGER id PK
        INTEGER device_id FK
        TEXT measured_at
        REAL rtt_ms
        REAL packet_loss_pct
        INTEGER sent
        INTEGER received
        TEXT status
        TEXT error
    }
    PORT_CHECKS {
        INTEGER id PK
        INTEGER device_id FK
        INTEGER port
        TEXT protocol
        TEXT service
        TEXT state
        TEXT checked_at
    }
    DNS_CHECKS {
        INTEGER id PK
        TEXT domain
        TEXT server
        TEXT resolved_ips
        REAL response_time_ms
        INTEGER success
        TEXT error_code
        TEXT error_message
        TEXT checked_at
    }
    ALERTS {
        INTEGER id PK
        INTEGER device_id FK
        INTEGER rule_id FK
        TEXT type
        TEXT severity
        TEXT message
        REAL value
        REAL threshold
        TEXT status
        TEXT created_at
        TEXT last_seen
        TEXT acknowledged_at
        TEXT resolved_at
    }
    ALERT_RULES {
        INTEGER id PK
        TEXT type UK
        REAL threshold
        INTEGER enabled
        TEXT severity
        TEXT updated_at
    }
    STATUS_CHANGES {
        INTEGER id PK
        INTEGER device_id FK
        TEXT changed_at
        TEXT old_status
        TEXT new_status
    }
    EVENTS {
        INTEGER id PK
        TEXT occurred_at
        TEXT category
        TEXT severity
        INTEGER device_id FK
        TEXT message
        TEXT details
    }
    REPORTS {
        INTEGER id PK
        TEXT kind
        TEXT period_start
        TEXT period_end
        TEXT format
        TEXT file_path
        TEXT created_at
    }
    SCHEMA_VERSION {
        INTEGER version PK
        TEXT applied_at
    }
    SETTINGS {
        TEXT key PK
        TEXT value
        TEXT updated_at
    }
```

## 2. Táblák részletesen

### 2.1. `devices` – ismert eszközök

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK, AUTOINCREMENT | Belső azonosító |
| `ip` | TEXT | NOT NULL, UNIQUE | IPv4 cím (kanonikus formában) |
| `mac` | TEXT | NULL | MAC-cím `AA:BB:CC:DD:EE:FF` formában; `NULL` = nem deríthető ki |
| `hostname` | TEXT | NULL | Reverse DNS hostnév; `NULL` = ismeretlen |
| `device_type` | TEXT | NULL | Pl. router, switch, server, client, other; `NULL` = ismeretlen |
| `category_source` | TEXT | NOT NULL, DEFAULT 'unknown' | `detected` / `inferred` / `unknown` – az adat bizonyossága (FR-03) |
| `is_known` | INTEGER | NOT NULL, DEFAULT 0 | 1 = elfogadott/ismert eszköz, 0 = új/ismeretlen |
| `status` | TEXT | NOT NULL, DEFAULT 'unknown' | `online` / `offline` / `unknown` |
| `offline_since` | TEXT | NULL | Az offline állapot kezdete (UTC), ha offline |
| `first_seen` | TEXT | NOT NULL | Első észlelés időpontja |
| `last_seen` | TEXT | NOT NULL | Utolsó sikeres észlelés időpontja |
| `notes` | TEXT | NULL | Felhasználói megjegyzés |

Megjegyzés: a `mac` egyedi azonosító szerepét is betöltheti a valós hálózatban, de technikailag nem mindig érhető el; az `ip` a tábla egyedi kulcsa (a helyi hálózatban egy IP-hez egy eszköz tartozik egy időpontban). Ha ugyanaz a MAC új IP-t kap, a rendszer az `is_known` alapján „ismert MAC” jelöléssel kezeli (a `hostname`/`mac` egyezés alapján) – ez a W5S2 feladata részletesen.

### 2.2. `measurements` – ping mérések

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `device_id` | INTEGER | FK → `devices(id)` ON DELETE CASCADE, NOT NULL | Melyik eszköz |
| `measured_at` | TEXT | NOT NULL | Mérés időpontja (UTC, ISO 8601) |
| `rtt_ms` | REAL | NULL | Átlagos RTT ms-ban; offline esetén `NULL` |
| `rtt_min_ms` | REAL | NULL | Legkisebb RTT |
| `rtt_max_ms` | REAL | NULL | Legnagyobb RTT |
| `packet_loss_pct` | REAL | NOT NULL | Csomagvesztés % (0–100) |
| `sent` | INTEGER | NOT NULL | Elküldött csomagok |
| `received` | INTEGER | NOT NULL | Fogadott csomagok |
| `status` | TEXT | NOT NULL | `online` / `offline` |
| `error` | TEXT | NULL | Hibaüzenet, ha volt |

Index: `idx_measurements_device_time (device_id, measured_at)`.

### 2.3. `port_checks` – portellenőrzések

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `device_id` | INTEGER | FK → `devices(id)` ON DELETE CASCADE, NOT NULL | Cél eszköz |
| `port` | INTEGER | NOT NULL, CHECK (port BETWEEN 1 AND 65535) | Portszám |
| `protocol` | TEXT | NOT NULL, DEFAULT 'tcp' | Protokoll |
| `service` | TEXT | NULL | Ismert szolgáltatásnév (pl. ssh, http) |
| `state` | TEXT | NOT NULL | `open` / `closed` / `filtered` |
| `checked_at` | TEXT | NOT NULL | Ellenőrzés időpontja |

Index: `idx_port_checks_device (device_id, checked_at)`.

### 2.4. `dns_checks` – DNS diagnosztika

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `domain` | TEXT | NOT NULL | Lekérdezett domain |
| `server` | TEXT | NULL | Használt névszerver IP (ha nem a rendszeré) |
| `resolved_ips` | TEXT | NULL | Vesszővel elválasztott IP-k JSON-ben (`["1.2.3.4"]`) |
| `response_time_ms` | REAL | NULL | Válaszidő |
| `success` | INTEGER | NOT NULL | 1 = sikeres, 0 = sikertelen |
| `error_code` | TEXT | NULL | Pl. `NXDOMAIN`, `TIMEOUT` |
| `error_message` | TEXT | NULL | Részletes hibaüzenet |
| `checked_at` | TEXT | NOT NULL | Időpont |

Index: `idx_dns_checks_domain_time (domain, checked_at)`.

### 2.5. `alert_rules` – riasztási szabályok

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `type` | TEXT | NOT NULL, UNIQUE | `offline`, `high_latency`, `new_device`, `dns_error`, `long_outage` |
| `threshold` | REAL | NULL | Küszöbérték (ms, db, perc) jelentése típusfüggő |
| `enabled` | INTEGER | NOT NULL, DEFAULT 1 | 1 = aktív szabály |
| `severity` | TEXT | NOT NULL | `info` / `warning` / `critical` |
| `updated_at` | TEXT | NOT NULL | Utolsó módosítás |

A szabályok elsődleges forrása a `config.yaml`; a tábla a futásidejű, módosított értékeket (API-n keresztüli változtatást) tárolja. Induláskor a config alapértékei szinkronizálódnak.

### 2.6. `alerts` – riasztások

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `device_id` | INTEGER | FK → `devices(id)` ON DELETE SET NULL, NULL | Kapcsolódó eszköz (lehet NULL, pl. DNS) |
| `rule_id` | INTEGER | FK → `alert_rules(id)` ON DELETE SET NULL, NULL | Kiváltó szabály |
| `type` | TEXT | NOT NULL | Riasztás típusa |
| `severity` | TEXT | NOT NULL | Súlyosság |
| `message` | TEXT | NOT NULL | Ember által olvasható üzenet (magyar) |
| `value` | REAL | NULL | Mért érték (pl. RTT ms) |
| `threshold` | REAL | NULL | Alkalmazott küszöb |
| `status` | TEXT | NOT NULL, DEFAULT 'active' | `active` / `acknowledged` / `resolved` |
| `created_at` | TEXT | NOT NULL | Létrejött |
| `last_seen` | TEXT | NOT NULL | Utolsó előfordulás (ismétlődő feltételnél frissül) |
| `acknowledged_at` | TEXT | NULL | Visszaigazolás ideje |
| `resolved_at` | TEXT | NULL | Megoldás ideje |

Index: `idx_alerts_active (status, device_id, type)`.

### 2.7. `status_changes` – állapotváltozások

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `device_id` | INTEGER | FK → `devices(id)` ON DELETE CASCADE, NOT NULL | Eszköz |
| `changed_at` | TEXT | NOT NULL | Változás ideje |
| `old_status` | TEXT | NOT NULL | Előző állapot |
| `new_status` | TEXT | NOT NULL | Új állapot |

Index: `idx_status_changes_device_time (device_id, changed_at)`.

### 2.8. `events` – eseménynapló

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `occurred_at` | TEXT | NOT NULL | Időpont |
| `category` | TEXT | NOT NULL | Pl. `discovery`, `monitor`, `alert`, `dns`, `security`, `system` |
| `severity` | TEXT | NOT NULL | `info` / `warning` / `error` / `critical` |
| `device_id` | INTEGER | FK → `devices(id)` ON DELETE SET NULL, NULL | Kapcsolódó eszköz |
| `message` | TEXT | NOT NULL | Rövid leírás |
| `details` | TEXT | NULL | Extra adat JSON formában (pl. hálózati művelet paraméterei) |

Index: `idx_events_time (occurred_at)`, `idx_events_category (category, occurred_at)`.

### 2.9. `reports` – generált riportok nyilvántartása

| Mező | Típus | Tulajdonságok | Leírás |
|---|---|---|---|
| `id` | INTEGER | PK | – |
| `kind` | TEXT | NOT NULL | `daily` / `weekly` |
| `period_start` | TEXT | NOT NULL | Időszak kezdete |
| `period_end` | TEXT | NOT NULL | Időszak vége |
| `format` | TEXT | NOT NULL | `csv` / `pdf` |
| `file_path` | TEXT | NOT NULL | Fájl útvonala a `reports/` alatt |
| `created_at` | TEXT | NOT NULL | Generálás ideje |

### 2.10. `schema_version` és `settings`

| Tábla | Mező | Típus | Leírás |
|---|---|---|---|
| `schema_version` | `version` | INTEGER PK | Séma verziószáma |
| `schema_version` | `applied_at` | TEXT | Mikor lett alkalmazva |
| `settings` | `key` | TEXT PK | Beállítás kulcsa (pl. `monitor.interval_sec`) |
| `settings` | `value` | TEXT | Érték (JSON vagy szöveg) |
| `settings` | `updated_at` | TEXT | Módosítás ideje |

## 3. SQL DDL (terv)

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS schema_version (
    version     INTEGER PRIMARY KEY,
    applied_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS devices (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    ip               TEXT NOT NULL UNIQUE,
    mac              TEXT,
    hostname         TEXT,
    device_type      TEXT,
    category_source  TEXT NOT NULL DEFAULT 'unknown'
                     CHECK (category_source IN ('detected','inferred','unknown')),
    is_known         INTEGER NOT NULL DEFAULT 0 CHECK (is_known IN (0,1)),
    status           TEXT NOT NULL DEFAULT 'unknown'
                     CHECK (status IN ('online','offline','unknown')),
    offline_since    TEXT,
    first_seen       TEXT NOT NULL,
    last_seen        TEXT NOT NULL,
    notes            TEXT
);

CREATE TABLE IF NOT EXISTS measurements (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id        INTEGER NOT NULL REFERENCES devices(id) ON DELETE CASCADE,
    measured_at      TEXT NOT NULL,
    rtt_ms           REAL,
    rtt_min_ms       REAL,
    rtt_max_ms       REAL,
    packet_loss_pct  REAL NOT NULL DEFAULT 100,
    sent             INTEGER NOT NULL DEFAULT 0,
    received         INTEGER NOT NULL DEFAULT 0,
    status           TEXT NOT NULL CHECK (status IN ('online','offline')),
    error            TEXT
);
CREATE INDEX IF NOT EXISTS idx_measurements_device_time
    ON measurements(device_id, measured_at);

CREATE TABLE IF NOT EXISTS port_checks (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id   INTEGER NOT NULL REFERENCES devices(id) ON DELETE CASCADE,
    port        INTEGER NOT NULL CHECK (port BETWEEN 1 AND 65535),
    protocol    TEXT NOT NULL DEFAULT 'tcp',
    service     TEXT,
    state       TEXT NOT NULL CHECK (state IN ('open','closed','filtered')),
    checked_at  TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_port_checks_device
    ON port_checks(device_id, checked_at);

CREATE TABLE IF NOT EXISTS dns_checks (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    domain            TEXT NOT NULL,
    server            TEXT,
    resolved_ips      TEXT,
    response_time_ms  REAL,
    success           INTEGER NOT NULL CHECK (success IN (0,1)),
    error_code        TEXT,
    error_message     TEXT,
    checked_at        TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_dns_checks_domain_time
    ON dns_checks(domain, checked_at);

CREATE TABLE IF NOT EXISTS alert_rules (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    type         TEXT NOT NULL UNIQUE,
    threshold    REAL,
    enabled      INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0,1)),
    severity     TEXT NOT NULL CHECK (severity IN ('info','warning','critical')),
    updated_at   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS alerts (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id        INTEGER REFERENCES devices(id) ON DELETE SET NULL,
    rule_id          INTEGER REFERENCES alert_rules(id) ON DELETE SET NULL,
    type             TEXT NOT NULL,
    severity         TEXT NOT NULL CHECK (severity IN ('info','warning','critical')),
    message          TEXT NOT NULL,
    value            REAL,
    threshold        REAL,
    status           TEXT NOT NULL DEFAULT 'active'
                     CHECK (status IN ('active','acknowledged','resolved')),
    created_at       TEXT NOT NULL,
    last_seen        TEXT NOT NULL,
    acknowledged_at  TEXT,
    resolved_at      TEXT
);
CREATE INDEX IF NOT EXISTS idx_alerts_active
    ON alerts(status, device_id, type);

CREATE TABLE IF NOT EXISTS status_changes (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id   INTEGER NOT NULL REFERENCES devices(id) ON DELETE CASCADE,
    changed_at  TEXT NOT NULL,
    old_status  TEXT NOT NULL,
    new_status  TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_status_changes_device_time
    ON status_changes(device_id, changed_at);

CREATE TABLE IF NOT EXISTS events (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    occurred_at  TEXT NOT NULL,
    category     TEXT NOT NULL,
    severity     TEXT NOT NULL CHECK (severity IN ('info','warning','error','critical')),
    device_id    INTEGER REFERENCES devices(id) ON DELETE SET NULL,
    message      TEXT NOT NULL,
    details      TEXT
);
CREATE INDEX IF NOT EXISTS idx_events_time ON events(occurred_at);
CREATE INDEX IF NOT EXISTS idx_events_category ON events(category, occurred_at);

CREATE TABLE IF NOT EXISTS reports (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    kind          TEXT NOT NULL CHECK (kind IN ('daily','weekly')),
    period_start  TEXT NOT NULL,
    period_end    TEXT NOT NULL,
    format        TEXT NOT NULL CHECK (format IN ('csv','pdf')),
    file_path     TEXT NOT NULL,
    created_at    TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS settings (
    key         TEXT PRIMARY KEY,
    value       TEXT NOT NULL,
    updated_at  TEXT NOT NULL
);

INSERT OR IGNORE INTO schema_version(version, applied_at)
VALUES (1, strftime('%Y-%m-%dT%H:%M:%SZ','now'));
```

## 4. Kapcsolatok összefoglalva

| Kapcsolat | Típus | Szabály |
|---|---|---|
| `devices` → `measurements` | 1:N | Eszköz törlése → mérései törlődnek (CASCADE) |
| `devices` → `port_checks` | 1:N | CASCADE |
| `devices` → `status_changes` | 1:N | CASCADE |
| `devices` → `alerts` | 1:N | Eszköz törlése → riasztás megmarad, `device_id` NULL (SET NULL) |
| `devices` → `events` | 1:N | SET NULL |
| `alert_rules` → `alerts` | 1:N | Szabály törlése → `rule_id` NULL |
| `dns_checks` | önálló | Domainhez kötött, nem eszközhöz |

## 5. Példák

### 5.1. Példa sorok

```sql
INSERT INTO devices(ip, mac, hostname, device_type, category_source, is_known,
                    status, first_seen, last_seen)
VALUES ('192.168.1.1', 'AA:BB:CC:11:22:33', 'router.home', 'router', 'inferred', 1,
        'online', '2026-12-15T08:00:00Z', '2026-12-15T09:00:00Z');
-- id = 1

INSERT INTO measurements(device_id, measured_at, rtt_ms, rtt_min_ms, rtt_max_ms,
                         packet_loss_pct, sent, received, status)
VALUES (1, '2026-12-15T09:00:00Z', 2.4, 1.9, 3.1, 0.0, 4, 4, 'online');

INSERT INTO alerts(device_id, rule_id, type, severity, message, value, threshold,
                   status, created_at, last_seen)
VALUES (1, 1, 'high_latency', 'warning', 'Magas válaszidő: 182.5 ms (küszöb: 150 ms)',
        182.5, 150, 'active', '2026-12-15T09:05:00Z', '2026-12-15T09:05:00Z');
```

### 5.2. Hasznos lekérdezések

```sql
-- Aktív és offline eszközök száma (dashboard összesítő)
SELECT status, COUNT(*) AS db FROM devices GROUP BY status;

-- Egy eszköz utolsó 24 órás átlagos RTT-je és vesztesége
SELECT AVG(rtt_ms) AS avg_rtt, AVG(packet_loss_pct) AS avg_loss
FROM measurements
WHERE device_id = 1
  AND measured_at >= '2026-12-14T09:00:00Z';

-- Aktív riasztások súlyosság szerint
SELECT severity, COUNT(*) FROM alerts
WHERE status = 'active' GROUP BY severity;

-- Napi riport: eszközönkénti átlag RTT az adott napon
SELECT d.ip, d.hostname, ROUND(AVG(m.rtt_ms), 2) AS avg_rtt_ms,
       ROUND(AVG(m.packet_loss_pct), 2) AS avg_loss_pct, COUNT(m.id) AS samples
FROM devices d
LEFT JOIN measurements m
       ON m.device_id = d.id
      AND m.measured_at >= '2026-12-15T00:00:00Z'
      AND m.measured_at <  '2026-12-16T00:00:00Z'
GROUP BY d.id ORDER BY d.ip;

-- Kimaradások (offline állapotváltozások) listája
SELECT d.ip, sc.changed_at, sc.new_status
FROM status_changes sc JOIN devices d ON d.id = sc.device_id
WHERE sc.changed_at >= '2026-12-15T00:00:00Z'
ORDER BY sc.changed_at;

-- Keresés eseménynaplóban kategóriára és időre
SELECT occurred_at, category, severity, message
FROM events
WHERE category = 'alert' AND occurred_at >= '2026-12-14T00:00:00Z'
ORDER BY occurred_at DESC LIMIT 50;
```

### 5.3. Példa: eszköz upsert (W4S2)

```sql
INSERT INTO devices(ip, mac, hostname, device_type, category_source, is_known,
                    status, first_seen, last_seen)
VALUES (?, ?, ?, ?, ?, ?, 'unknown', ?, ?)
ON CONFLICT(ip) DO UPDATE SET
    mac = COALESCE(excluded.mac, devices.mac),
    hostname = COALESCE(excluded.hostname, devices.hostname),
    last_seen = excluded.last_seen;
```

(A `COALESCE` megőrzi a korábban ismert adatot, ha az új felderítés nem talált értéket.)

## 6. Adatmegőrzés és karbantartás

- **Alapverzió:** nincs automatikus törlés; a mért adatmennyiség kis hálózaton kezelhető.
- **Későbbi bővítés (EXT-5):** `retention_days` beállítás, régi mérések törlése vagy heti összesítésbe tömörítése.
- **Biztonsági mentés:** a `scripts/backup_db.sh` egyszerűen lemásolja a `data/nexora.db` fájlt (a leállított monitor mellett, vagy SQLite `.backup` paranccsal).
- Az adatbázis fájl, a naplók és a riportok **nem kerülnek a Git repóba** (`.gitignore`).
