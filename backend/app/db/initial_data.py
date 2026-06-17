from app.db.session import database
from app.services.user_service import create_user, get_user_by_username


async def init_db() -> None:
    if await get_user_by_username(database, "admin") is None:
        await create_user(database, username="admin", password="admin123")
