import pytest

from src.models.connection.db_connection_handler import DbConnectionHandler


# integrity test
@pytest.mark.skip(reason="Integration with DB")
def test_db_connection():
    db_conn_handler = DbConnectionHandler()

    assert db_conn_handler.session is None

    with db_conn_handler as conn:
        assert conn.session is not None
