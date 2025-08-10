from flask import Blueprint, jsonify, request, make_response, Response, abort
from uuid_extensions import uuid7str
from ..utils.redis import redis_pool
import redis
import json
from ..utils.constants import CLASSIFICATION_RESULT

route = Blueprint("rest", __name__, url_prefix="/classification/rest")
db = redis.Redis(connection_pool=redis_pool)

@route.route("/", methods=["POST"])
def index () -> Response:
    '''POST /classification/rest '''

    if (request.method == "POST"):
        
        requestBody = request.get_json()

        data = json.dumps(requestBody)

        # issue Tracking Id
        uuid: str = uuid7str()

        # save Request
        result = db.hset("packeteye.c.req", uuid.upper(), data)
        if result < 1: abort(500)

        result = db.hset("packeteye.c.res", uuid.upper(), "")
        if result < 1: abort(500)

        # enqueue
        result = db.rpush("packeteye.c.que", uuid.upper())
        if result < 1: abort(500)

        # Return Response
        response_body = {
            "uuid": uuid
        }
        response = make_response(jsonify(response_body))
        response.status_code = 202
        return response
        

@route.route("/<string:uuid>", methods=["GET"])
def uuid (uuid: str):
    '''GET /classification/rest/{uuid} '''

    if (request.method == "GET"):
        
        if (uuid == None or len(uuid) < 36): abort(400)
        
        result = db.hget("packeteye.c.res", uuid.upper())
        if (result == None):
            response = make_response()
            response.status_code = 404
            return response
        elif (len(result) == 0):
            response = make_response()
            response.status_code = 204
            return response
        class_value = int(bytes(result).decode("utf-8"))
        
        result_reqbody = db.hget("packeteye.c.req", uuid.upper())

        # if has 
        response_body = {
            "uuid": uuid,
            "class": class_value,
            "class_str": CLASSIFICATION_RESULT[class_value],
            "request": {} if result_reqbody == None else dict(json.loads(result_reqbody))
        }
        response = make_response(jsonify(response_body))
        response.status_code = 200
        return response