from pydantic import BaseModel, Field, EmailStr

class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)

class UserUpdate(BaseModel):
    username: str | None = Field(default = None, min_length=3, max_length=50)
    email: EmailStr | None = Field(default = None)

class UserResponse(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr