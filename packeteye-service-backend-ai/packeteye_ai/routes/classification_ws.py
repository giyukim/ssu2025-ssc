from flask import Blueprint, jsonify, request, make_response, Response, abort, session, redirect
from uuid_extensions import uuid7str
from ..utils import redis

route = Blueprint("ws", __name__, url_prefix="/classification/ws")

@route.route("/", methods=["GET"])
def index():
    if request.method == "POST":
        session["sessId"] = request.form["sessId"]
        
        return redirect("/classification/ws/session")
    
    