import packeteye_ai as service
import packeteye_ai.utils.config as config

app = service.create_app(debug=config.DEBUG)

if __name__ == "__main__":
    service.socketio.run(
        app=app,
        host=config.SERVER_HOST,
        port=config.SERVER_PORT,
        allow_unsafe_werkzeug=True
    )