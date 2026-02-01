from src.controllers.user_finder import UserFinder
from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.repositories.user_repository import UserRepository
from src.views.user_finder_view import UserFinderView


def user_finder_composer() -> UserFinderView:
    conn = DbConnectionHandler()
    view = UserFinderView(UserFinder(UserRepository(conn)))

    return view
