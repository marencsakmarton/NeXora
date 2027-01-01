from datetime import datetime, timezone


def upsert_device(conn, data):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sql = """
        INSERT INTO devices (ip, mac, hostname, device_type, first_seen, last_seen)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(ip) DO UPDATE SET
            mac = COALESCE(excluded.mac, devices.mac),
            hostname = COALESCE(excluded.hostname, devices.hostname),
            device_type = COALESCE(excluded.device_type, devices.device_type),
            last_seen = excluded.last_seen
    """
    conn.execute(sql, (data["ip"], data.get("mac"), data.get("hostname"),
                       data.get("device_type"), now, now))
    conn.commit()
    return get_by_ip(conn, data["ip"])["id"]

def get_by_ip(conn, ip):
    row = conn.execute("SELECT * FROM devices WHERE ip = ?", (ip,)).fetchone()
    return row

def get_by_mac(conn, mac):
    row = conn.execute("SELECT * FROM devices WHERE mac = ?", (mac,)).fetchone()
    return row

def list_devices(conn):
    rows = conn.execute("SELECT * FROM devices ORDER BY ip").fetchall()
    return rows

def set_status(conn, device_id, status, offline_since=None):
    conn.execute(
        "UPDATE devices SET status = ?, offline_since = ? WHERE id = ?",
        (status, offline_since, device_id),
    )
    conn.commit()

