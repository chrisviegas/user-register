import pytest

from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.repositories.user_repository import UserRepository


@pytest.mark.skip(reason="Insert in DB")
def test_user_repository():
    db_conn = DbConnectionHandler()
    repo = UserRepository(db_conn)

    repo.insert_user(person_name="Chris", age=21, height=1.68)
    user = repo.get_user(1)

    assert isinstance(user, list)
    assert len(user) == 1
