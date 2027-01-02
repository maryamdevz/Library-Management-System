from app.users.schemas import User, UserLogin
from app.users.models import UserModel
from fastapi import HTTPException, status, Request
from pwdlib import PasswordHash
from sqlalchemy import func
import jwt
from app.utils.settings import settings
from datetime import datetime, timedelta

password_hash = PasswordHash.recommended()

# Helper Function
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

# Helper Function
def get_password_hash(password):
    return password_hash.hash(password)


def register_user(user: User, db):
    username_exists = db.query(UserModel).filter(
            func.lower(UserModel.username) == user.username.lower()
        ).first()
    if username_exists:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username already exists"
        )

    email_exists = db.query(UserModel).filter(
            UserModel.email == user.email
        ).first()    
    if email_exists:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email already exists"
        )
    hash_password = get_password_hash(user.password)
    data = user.model_dump()

    new_user = UserModel(
        username = data['username'],
        email = data['email'],
        hash_password = hash_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login(user_info: UserLogin, db):
    if '@' in user_info.identifier:
        user = db.query(UserModel).filter(
            UserModel.email == user_info.identifier
        ).first()
    else:
        user = db.query(UserModel).filter(
            func.lower(UserModel.username) == user_info.identifier.lower()
        ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No user with '{user_info.identifier}' found"
        )
    
    pass_check = verify_password(user_info.password.get_secret_value(), user.hash_password)
    if not pass_check:
        raise HTTPException(
            status_code=409,
            detail="Incorrect Password"
        )

    exp_time = datetime.now() + timedelta(minutes=settings.EXP_MINS)

    token = jwt.encode({"_id": user.user_id, "exp": exp_time}, settings.SECRET_KEY, settings.ALGORITHM)

    return{
        "token": token
    }

def get_all_users(db):
    users = db.query(UserModel).all()    
    return users

def get_single_user(user_id, db):
    user = db.get(UserModel, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No user with id '{user_id}' found"
        )

    return user

def delete_user(user_id, db):
    user = db.get(UserModel, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No user with id '{user_id}' found"
        )

    db.delete(user)
    db.commit()

    return None

def update_info(user, user_id, db):
    existing = db.get(UserModel, user_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No user with id '{user_id}' found"
        )

    updated = user.model_dump(exclude_unset=True)
    for field, value in updated.items():
        setattr(existing, field, value)
    
    db.commit()
    db.refresh(existing)

    return existing


def assign_role(user_id, new_role, db):
    user = db.get(UserModel, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No user with id '{user_id}' found"
        )
    
    user.role = new_role   
    db.commit()
    db.refresh(user)
    
    return user