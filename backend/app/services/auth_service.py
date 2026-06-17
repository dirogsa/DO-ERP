from app.services.user_service import get_user_by_username
from app.utils.security import verify_password, create_access_token


async def authenticate_user(db, username: str, password: str) -> dict | None:
    user = await get_user_by_username(db, username)
    if not user or not verify_password(password, user["hashed_password"]):
        return None
    return user


def create_user_token(user: dict) -> str:
    return create_access_token(subject=user["username"])
