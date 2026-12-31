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