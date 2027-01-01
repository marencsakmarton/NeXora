from nexora.storage.devices import (
    get_by_ip,
    get_by_mac,
    list_devices,
    set_status,
    upsert_device,
)


def test_upsert_returns_id(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})
    assert isinstance(device_id, int)
    assert get_by_ip(db_connection, "192.168.1.1")["id"] == device_id

def test_upsert_same_ip_updates(db_connection):
    first_id = upsert_device(db_connection, {
        "ip": "192.168.1.1",
        "hostname": "a",
        "mac": "AA:BB:CC:11:22:33",
    })
    second_id = upsert_device(db_connection, {
        "ip": "192.168.1.1",
        "hostname": "b",
    })

    assert first_id == second_id
    row = get_by_ip(db_connection, "192.168.1.1")
    assert row["hostname"] == "b"
    assert row["mac"] == "AA:BB:CC:11:22:33"

def test_get_by_mac_and_list(db_connection):
    upsert_device(db_connection, {"ip": "192.168.1.2", "mac": "AA:BB:CC:11:22:33"})
    upsert_device(db_connection, {"ip": "192.168.1.1"})

    found = get_by_mac(db_connection, "AA:BB:CC:11:22:33")
    assert found["ip"] == "192.168.1.2"

    devices = list_devices(db_connection)
    assert len(devices) == 2
    assert devices[0]["ip"] == "192.168.1.1"
    assert devices[1]["ip"] == "192.168.1.2"

def test_set_status_offline(db_connection):
    device_id = upsert_device(db_connection, {"ip": "192.168.1.1"})
    set_status(db_connection, device_id, "offline", "2026-12-15T10:00:00Z")

    row = get_by_ip(db_connection, "192.168.1.1")
    assert row["status"] == "offline"
    assert row["offline_since"] == "2026-12-15T10:00:00Z"