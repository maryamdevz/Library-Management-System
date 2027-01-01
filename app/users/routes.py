from fastapi import APIRouter, Depends, Query, Path
from app.users.schemas import User, UserResponse, UserUpdate
from app.utils.db import get_db
from sqlalchemy.orm import Session
from app.users import controller

user_routes = APIRouter(prefix="/user")

@user_routes.post("/register", response_model=UserResponse)
def register_user(user: User, db: Session = Depends(get_db)):
    return controller.register_user(user, db)

@user_routes.get("/all_users", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    return controller.get_all_users(db)

@user_routes.get("/{user_id}", response_model=UserResponse)
def get_single_user(user_id: int = Path(..., ge=1), db: Session = Depends(get_db)):
    return controller.get_single_user(user_id, db)

@user_routes.delete("/delete/{user_id}", status_code=204)
def delete_user(user_id: int = Path(..., ge=1), db: Session = Depends(get_db)):
    return controller.delete_user(user_id, db)

@user_routes.patch("/update_info/{user_id}", response_model=UserResponse, status_code=200)
def update_info(user: UserUpdate, user_id: int = Path(..., ge=1), db: Session = Depends(get_db)):
    return controller.update_info(user, user_id, db)
