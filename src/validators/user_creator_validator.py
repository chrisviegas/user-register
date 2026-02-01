from typing import Any

from pydantic import BaseModel, ValidationError, constr

from src.errors.error_types.http_unprocessable_entity import (
    HttpUnprocessableEntityError,
)


def user_creator_validator(http_request: Any) -> None:
    class BodyData(BaseModel):
        person_name: constr(min_length=1)  # type:ignore
        age: int
        height: float

    try:
        BodyData(**http_request.body)
    except ValidationError as e:
        raise HttpUnprocessableEntityError(e.errors()) from e  # type:ignore
