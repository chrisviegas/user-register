from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.entities.user import User
from src.models.repositories.interfaces.user_repository import IUserRepository


class UserRepository(IUserRepository):
    def __init__(self, db_conn: DbConnectionHandler) -> None:
        self.db_conn = db_conn

    def insert_user(self, person_name: str, age: int, height: float) -> User:
        with self.db_conn as db:
            try:
                new_user = User(person_name=person_name, age=age, height=height)
                db.session.add(new_user)  # type: ignore
                db.session.commit()  # type: ignore
                return new_user
            except Exception as e:
                db.session.rollback()  # type: ignore
                raise e

    def get_user(self, person_name: str) -> list[User]:
        with self.db_conn as db:
            users = db.session.query(User).filter(User.person_name == person_name).all()  # type: ignore
            return users
