from abc import ABC, abstractmethod


class IUserFinder(ABC):
    @abstractmethod
    def get_by_person_name(self, person_name: str) -> dict:
        pass
