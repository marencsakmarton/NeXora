from datetime import datetime, timezone

def add_measurement(conn, data):
    measured_at = data.get("measured_at") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sql = """
        INSERT INTO measurements (device_id, measured_at, rtt_ms, rtt_min_ms, rtt_max_ms,
                                  packet_loss_pct, sent, received, status, error)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    cur = conn.execute(sql, (
        data["device_id"],
        measured_at,
        data.get("rtt_ms"),
        data.get("rtt_min_ms"),
        data.get("rtt_max_ms"),
        data.get("packet_loss_pct", 100),
        data.get("sent", 0),
        data.get("received", 0),
        data["status"],
        data.get("error"),
    ))
    conn.commit()
    return cur.lastrowid


def get_latest_for_device(conn, device_id):
    return conn.execute(
        "SELECT * FROM measurements WHERE device_id = ? "
        "ORDER BY measured_at DESC LIMIT 1",
        (device_id,),
    ).fetchone()


def get_history(conn, device_id, since, until):
    return conn.execute(
        "SELECT * FROM measurements "
        "WHERE device_id = ? AND measured_at >= ? AND measured_at <= ? "
        "ORDER BY measured_at",
        (device_id, since, until),
    ).fetchall()


def get_average_rtt(conn, device_id, since=None):
    row = conn.execute(
        "SELECT AVG(rtt_ms) AS avg_rtt FROM measurements "
        "WHERE device_id = ? AND measured_at >= ?",
        (device_id, since or ""),
    ).fetchone()
    return row["avg_rtt"]