from abc import ABC, abstractmethod


class IUserCreator(ABC):
    @abstractmethod
    def insert_user(self, person_name: str, age: int, height: float) -> dict:
        pass
