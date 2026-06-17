from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.models.user import User
from app.services.user_service import get_user_by_username, create_user


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if not get_user_by_username(db, "admin"):
            create_user(db, username="admin", password="admin123")
    finally:
        db.close()
