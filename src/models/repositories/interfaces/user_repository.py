from abc import ABC, abstractmethod

from src.models.entities.user import User


class IUserRepository(ABC):
    @abstractmethod
    def insert_user(self, person_name: str, age: int, height: float) -> User:
        pass

    @abstractmethod
    def get_user(self, person_name: str) -> list[User]:
        pass
