from src.controllers.interfaces.user_finder import IUserFinder
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse


class UserFinderView:
    def __init__(self, controller: IUserFinder) -> None:
        self.__controller = controller

    def handle_get_by_person_name(self, req: HttpRequest) -> HttpResponse:
        try:
            person_name = req.param["person_name"]  # type:ignore

            response = self.__controller.get_by_person_name(person_name)

            return HttpResponse(status_code=200, body=response)
        except Exception as e:
            return HttpResponse(body={"error": str(e)}, status_code=500)
