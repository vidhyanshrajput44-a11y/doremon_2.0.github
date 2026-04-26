import os
import eventlet
eventlet.monkey_patch()

from flask import Flask
from flask_socketio import SocketIO

from config import Config
from models import db

socketio = SocketIO(cors_allowed_origins="*", async_mode="eventlet")


def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    frontend_dir = os.path.abspath(os.path.join(base_dir, '..', 'frontend'))
    template_dir = os.path.join(frontend_dir, 'templates')
    static_dir = os.path.join(frontend_dir, 'static')

    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
    app.config.from_object(Config)

    db.init_app(app)
    socketio.init_app(app)

    from routes import routes_bp
    from socket_events import register_socket_events

    app.register_blueprint(routes_bp)
    register_socket_events(socketio)

    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    application = create_app()
    socketio.run(application, host="127.0.0.1", port=5000, debug=True)
