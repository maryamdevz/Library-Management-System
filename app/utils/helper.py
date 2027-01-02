from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.utils.settings import settings
from sqlalchemy import SQLColumnExpression
from jwt.exceptions import InvalidTokenError
from app.users.models import UserModel
from app.utils.db import get_db
import jwt


def is_authenticated(request: Request, db:Session = Depends(get_db)):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")

        token = token.split(" ")[-1]

        data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
        user_id = data.get("_id")
        
        user = db.query(UserModel).filter(UserModel.user_id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")
        
        return user

    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized, except")

def role_required(allowed_roles: list[str]):

    def check_role(
        current_user: UserModel = Depends(is_authenticated)
    ):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to perform this action"
            )

        return current_user

    return check_role