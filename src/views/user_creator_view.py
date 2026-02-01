from src.controllers.interfaces.user_creator import IUserCreator
from src.errors.error_handler import handle_errors
from src.validators.user_creator_validator import user_creator_validator
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse


class UserCreatorView:
    def __init__(self, controller: IUserCreator) -> None:
        self.__controller = controller

    def handle_insert_user(self, req: HttpRequest) -> HttpResponse:
        try:
            user_creator_validator(req)
            person_name = req.body["person_name"]  # type:ignore
            age = req.body["age"]  # type:ignore
            height = req.body["height"]  # type:ignore
            response = self.__controller.insert_user(person_name, age, height)

            return HttpResponse(status_code=201, body=response)
        except Exception as e:
            return handle_errors(e)
