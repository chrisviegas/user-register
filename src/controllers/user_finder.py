from src.controllers.interfaces.user_finder import IUserFinder
from src.errors.error_types.http_not_found import HttpNotFoundError
from src.models.entities.user import User
from src.models.repositories.interfaces.user_repository import IUserRepository


class UserFinder(IUserFinder):
    def __init__(self, user_repo: IUserRepository) -> None:
        self.__user_repo = user_repo

    def get_by_person_name(self, person_name: str) -> dict:
        users = self.__select_and_validate_user(person_name=person_name)
        return self.__format_response(users=users)

    def __select_and_validate_user(self, person_name: str) -> list:
        users = self.__user_repo.get_user(person_name=person_name)

        if not users or len(users) == 0:
            raise HttpNotFoundError("User was not found.")

        return users

    def __format_response(self, users: list[User]) -> dict:
        formatted_users = []

        for user in users:
            formatted_users.append(
                {
                    "id": user.id,
                    "person_name": user.person_name,
                    "age": user.age,
                    "height": user.height,
                }
            )
        return {
            "type": "User",
            "count": len(formatted_users),
            "attributes": formatted_users,
        }
