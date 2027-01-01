import pytest

from nexora.storage.db import init_db


@pytest.fixture
def db_connection():
    conn = init_db(":memory:")
    yield conn
    conn.close()