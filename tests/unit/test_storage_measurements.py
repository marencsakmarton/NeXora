from nexora.storage.devices import upsert_device
from nexora.storage.measurements import (
    add_measurement,
    get_average_rtt,
    get_history,
    get_latest_for_device,
)


def test_add_and_get_latest(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})
    add_measurement(db_connection, {
        "device_id": device_id,
        "status": "online",
        "rtt_ms": 2.4,
        "sent": 4,
        "received": 4,
        "packet_loss_pct": 0.0,
    })
    latest = get_latest_for_device(db_connection, device_id)
    assert latest["rtt_ms"] == 2.4
    assert latest["status"] == "online"

def test_history(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})
    add_measurement(db_connection, {
        "device_id": device_id,
        "status": "online",
        "rtt_ms": 2.0,
        "measured_at": "2026-12-15T09:00:00Z",
    })
    add_measurement(db_connection, {
        "device_id": device_id,
        "status": "online",
        "rtt_ms": 4.0,
        "measured_at": "2026-12-15T10:00:00Z",
    })

    rows = get_history(
        db_connection,
        device_id,
        since="2026-12-15T08:00:00Z",
        until="2026-12-15T09:30:00Z",
    )

    assert len(rows) == 1
    assert rows[0]["rtt_ms"] == 2.0

def test_average_rtt(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})
    add_measurement(db_connection, {
        "device_id": device_id,
        "status": "online",
        "rtt_ms": 4.0,
    })
    add_measurement(db_connection, {
        "device_id": device_id,
        "status": "online",
        "rtt_ms": 2.0,
    })

    assert get_average_rtt(db_connection, device_id) == 3.0

def test_average_rtt_empty(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})

    assert get_average_rtt(db_connection, device_id) is None
    
def test_offline_measurement(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})
    add_measurement(db_connection, {
        "device_id": device_id,
        "status": "offline",
    })
    latest = get_latest_for_device(db_connection, device_id)
    assert latest["rtt_ms"] is None
    assert latest["status"] == "offline"