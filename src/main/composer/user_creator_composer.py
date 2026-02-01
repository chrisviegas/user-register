from src.controllers.user_creator import UserCreator
from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.repositories.user_repository import UserRepository
from src.views.user_creator_view import UserCreatorView


def user_creator_composer() -> UserCreatorView:
    conn = DbConnectionHandler()
    view = UserCreatorView(UserCreator(UserRepository(conn)))

    return view
