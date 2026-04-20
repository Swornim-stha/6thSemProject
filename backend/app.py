import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from flask_cors import CORS
from config import Config
from extensions import db, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)

    # Init DB and JWT
    db.init_app(app)
    jwt.init_app(app)

    # CORS — allow all origins cleanly
    CORS(app,
         resources={r"/api/*": {"origins": "*"}},
         allow_headers=["Content-Type", "Authorization"],
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
         supports_credentials=False
    )

    # Register blueprints
    from routes.auth import auth_bp
    from routes.books import books_bp
    from routes.recommendations import rec_bp
    app.register_blueprint(auth_bp,  url_prefix="/api/auth")
    app.register_blueprint(books_bp, url_prefix="/api/books")
    app.register_blueprint(rec_bp,   url_prefix="/api/recommendations")

    # Create tables
    with app.app_context():
        from models.user import User
        from models.book import Book
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)