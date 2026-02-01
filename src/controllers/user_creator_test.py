import pytest

from src.controllers.user_creator import UserCreator


class UserRepositoryMock:
    def get_user(self, person_name: str) -> list:
        return []

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        return


class UserRepositoryMock2:
    def get_user(self, person_name: str) -> list:
        return [1, 2, 3]

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        return


def test_insert_user():
    repo_mock = UserRepositoryMock()
    user_creator = UserCreator(repo_mock)  # type:ignore

    person_name = "mock_mock"
    age = 33
    height = 1.78

    response = user_creator.insert_user(person_name=person_name, age=age, height=height)

    assert response["message"] == "User was registered with success."
    assert response["count"] == 1


def test_insert_user_with_error():
    repo_mock = UserRepositoryMock2()
    user_creator = UserCreator(repo_mock)  # type:ignore

    with pytest.raises(Exception) as exc_info:
        user_creator.insert_user("Chris", 20, 2.10)

    assert str(exc_info.value) == "User already exists."
