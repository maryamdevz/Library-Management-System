from app.users.schemas import User
from app.users.models import UserModel
from fastapi import HTTPException, status

def register_user(user: User, db):
    username_exists = db.query(UserModel).filter(
            UserModel.username == user.username
        ).first()
    if username_exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already exists"
        )

    email_exists = db.query(UserModel).filter(
            UserModel.email == user.email
        ).first()    
    if email_exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )

    data = user.model_dump()

    new_user = UserModel(
        username = data['username'],
        email = data['email'],
        hash_password = data['password']
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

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
