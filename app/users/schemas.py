from typing import Literal

from pydantic import BaseModel, Field, EmailStr, SecretStr

class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)

class UserUpdate(BaseModel):
    username: str | None = Field(default = None, min_length=3, max_length=50)
    email: EmailStr | None = Field(default = None)

class UserResponse(BaseModel):
    user_id: int
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    role: str

class UserLogin(BaseModel):
    identifier: str 
    password: SecretStr

class RoleUpdate(BaseModel):
    new_role: Literal["user", "admin", "moderator"]