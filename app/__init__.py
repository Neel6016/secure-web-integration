import os
from flask import Flask
from dotenv import load_dotenv
from .security import apply_security_headers

def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.after_request(apply_security_headers)

    from .routes import main_bp
    app.register_blueprint(main_bp)

    return app
