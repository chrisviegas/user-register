from flask import Blueprint, jsonify, request

from src.main.composer.user_creator_composer import user_creator_composer
from src.main.composer.user_finder_composer import user_finder_composer
from src.views.http_types.http_request import HttpRequest

user_routes_bp = Blueprint("user_routes", __name__)


@user_routes_bp.route("/user", methods=["POST"])
def registry_user():
    http_request = HttpRequest(body=request.json)

    user_creator = user_creator_composer()
    http_response = user_creator.handle_insert_user(http_request)

    return jsonify(http_response.body), http_response.status_code


@user_routes_bp.route("/user/<person_name>", methods=["GET"])
def get_user(person_name: str):
    http_request = HttpRequest(param={"person_name": person_name})

    user_finder = user_finder_composer()
    http_response = user_finder.handle_get_by_person_name(http_request)

    return jsonify(http_response.body), http_response.status_code
