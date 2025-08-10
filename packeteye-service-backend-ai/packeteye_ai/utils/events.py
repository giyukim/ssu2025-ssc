from flask_socketio import join_room, leave_room, emit, Namespace
from flask import session

class SocketNamepsace (Namespace):

    def on_connect(self):
        pass

    def on_disconnect(self):
        pass

    def on_joined(self, data):
        sessId = session.get("sessId") # get Session Id
        join_room(sessId) # join Session
        emit("status", {"msg": f"Joined Session({sessId})"}, room=sessId) # issue join message

    def on_text(self, data):
        sessId = session.get('sessId')
        emit('message', {'msg': data['msg']}, room=sessId)

    def on_left(self, data):
        sessId = session.get('room')
        leave_room(sessId)
        emit('status', {'msg': f"Left Session({sessId})"}, room=sessId)