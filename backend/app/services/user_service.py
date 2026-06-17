from app.utils.security import hash_password


async def get_user_by_username(db, username: str) -> dict | None:
    return await db["users"].find_one({"username": username})


async def create_user(db, username: str, password: str, is_active: bool = True) -> dict:
    user_data = {
        "username": username,
        "hashed_password": hash_password(password),
        "is_active": is_active,
    }
    result = await db["users"].insert_one(user_data)
    user_data["id"] = str(result.inserted_id)
    return user_data
