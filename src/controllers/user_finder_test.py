import pytest

from src.controllers.user_finder import UserFinder
from src.models.entities.user import User


class UserRepositoryMock:
    def __init__(self) -> None:
        self.get_user_att = {}

    def get_user(self, person_name: str) -> list:
        self.get_user_att["person_name"] = [person_name]
        return [User(id=12, person_name="mock", age=22, height=1.70)]


class UserRepositoryMock2:
    def __init__(self) -> None:
        self.get_user_att = {}

    def get_user(self, person_name: str) -> list:
        self.get_user_att["person_name"] = [person_name]
        return []


def test_get_by_person_name():
    person_name = "Christian"
    user_repo = UserRepositoryMock()
    user_finder = UserFinder(user_repo=user_repo)  # type:ignore

    response = user_finder.get_by_person_name(person_name=person_name)

    assert user_repo.get_user_att["person_name"] == [person_name]
    assert isinstance(response, dict)
    assert response["type"] == "User"
    assert "attributes" in response
    assert isinstance(response["attributes"], list)


def test_get_by_person_name_with_error():
    user_repo = UserRepositoryMock2()
    user_finder = UserFinder(user_repo=user_repo)  # type:ignore

    with pytest.raises(Exception) as exc_info:
        user_finder.get_by_person_name("Chris")

    assert str(exc_info.value) == "User was not find."
