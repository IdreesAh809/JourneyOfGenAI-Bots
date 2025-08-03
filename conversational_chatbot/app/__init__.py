from flask import Flask

def create_app():
    app = Flask(__name__)

    from .routes import main  # Make sure routes.py has `main = Blueprint(...)`
    app.register_blueprint(main)

    return app
