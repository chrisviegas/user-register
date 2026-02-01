from src.controllers.interfaces.user_creator import IUserCreator
from src.errors.error_types.http_bad_request import HttpBadRequest
from src.models.repositories.interfaces.user_repository import IUserRepository


class UserCreator(IUserCreator):
    def __init__(self, user_repo: IUserRepository) -> None:  # dependency inversion
        self.__user_repo = user_repo

    def insert_user(self, person_name: str, age: int, height: float) -> dict:
        self.__check_if_user_exists(person_name=person_name)
        self.__create_user(person_name=person_name, age=age, height=height)

        return self.__format_response()

    def __check_if_user_exists(self, person_name: str) -> None:
        user = self.__user_repo.get_user(person_name)

        if not user or len(user) == 0:
            return

        raise HttpBadRequest("User already exists.")

    def __create_user(self, person_name: str, age: int, height: float) -> None:
        self.__user_repo.insert_user(person_name=person_name, age=age, height=height)

    def __format_response(self) -> dict:
        return {
            "type": "User",
            "count": 1,
            "message": "User was registered with success.",
        }
