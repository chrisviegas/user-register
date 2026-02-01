from flask import Blueprint

user_routes_bp = Blueprint("user_routes", __name__)


@user_routes_bp.route("/user", methods=["POST"])
def registry_user():
    return {"route": "Register user"}, 200
