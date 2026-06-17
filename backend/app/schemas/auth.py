from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenPayload(BaseModel):
    sub: str | None = None
    exp: int | None = None

class UserLogin(BaseModel):
    username: str
    password: str

class UserRead(BaseModel):
    id: str
    username: str
    is_active: bool

    class Config:
        orm_mode = True
