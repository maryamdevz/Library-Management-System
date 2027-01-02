from sqlalchemy import Column, String, Integer
from app.utils.db import Base

class UserModel(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True)
    username = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hash_password = Column(String, nullable=False)
    role = Column(String(20), default="user", nullable=False)