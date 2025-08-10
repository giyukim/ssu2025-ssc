from flask import Flask
from flask_socketio import SocketIO

socketio = SocketIO(
    logger=True,
    engineio_logger=True
)

def create_app(debug=False):
    app = Flask(import_name=__name__)
    app.debug = debug

    socketio.init_app(app=app)

    from .utils.events import SocketNamepsace
    socketio.on_namespace(SocketNamepsace("/classification/ws"))
    
    from .routes import classification_rest, classification_ws
    app.register_blueprint(classification_rest.route)
    app.register_blueprint(classification_ws.route)

    return app