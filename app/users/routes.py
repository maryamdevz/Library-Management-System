from fastapi import APIRouter, Depends, Query, Path, Request, HTTPException
from app.users.models import UserModel
from app.users.schemas import RoleUpdate, User, UserResponse, UserUpdate, UserLogin
from app.utils.db import get_db
from sqlalchemy.orm import Session
from app.users import controller
from app.utils.helper import is_authenticated, role_required

user_routes = APIRouter(prefix="/user")

@user_routes.post("/register", response_model=UserResponse)
def register_user(user_info: User, db: Session = Depends(get_db)):
    return controller.register_user(user_info, db)

@user_routes.post("/login")
def login(user_info: UserLogin, db: Session = Depends(get_db)):
    return controller.login(user_info, db)

@user_routes.get("/all_users", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db), admin: UserModel = Depends(role_required(["admin"]))):
    return controller.get_all_users(db)

@user_routes.get("/{user_id}", response_model=UserResponse)
def get_single_user(user_id: int = Path(..., ge=1), db: Session = Depends(get_db), current_user: UserModel = Depends(is_authenticated)):
    if current_user.user_id != user_id and current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="You cannot access another user's information"
        )
    return controller.get_single_user(user_id, db)

@user_routes.delete("/delete/{user_id}", status_code=204)
def delete_user(user_id: int = Path(..., ge=1), db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    if user.user_id != user_id and user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="You cannot access another user's information"
        )
    return controller.delete_user(user_id, db)

@user_routes.patch("/update_info/{user_id}", response_model=UserResponse, status_code=200)
def update_info(user_update: UserUpdate, user_id: int = Path(..., ge=1), db: Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    if user.user_id != user_id and user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="You cannot access another user's information"
        )
    return controller.update_info(user_update, user_id, db)

@user_routes.patch("/assign_role/{user_id}", response_model=UserResponse, status_code=200)
def assign_role(new_role: RoleUpdate, user_id: int = Path(..., ge=1), db: Session = Depends(get_db), admin: UserModel = Depends(role_required(["admin"]))):
    return controller.assign_role(user_id, new_role.new_role, db)