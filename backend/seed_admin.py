import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from extensions import db
from models.user import User

def seed_admin():
    app = create_app()
    with app.app_context():
        # Only create if doesn't exist
        existing = User.query.filter_by(email="admin@books.com").first()
        if existing:
            print("✅ Admin already exists")
            return

        admin = User(
            username="admin",
            email="admin@books.com",
            is_admin=True
        )
        admin.set_password("admin123")
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin created — email: admin@books.com | password: admin123")

if __name__ == "__main__":
    seed_admin()
    