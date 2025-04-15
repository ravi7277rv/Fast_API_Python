# routes/user_routes.py

from fastapi import APIRouter, Body

from controllers import userControllers

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/")
def list_users():
    return userControllers.get_users()


@router.post("/")
def add_user(user: dict = Body(...)):
    return userControllers.create_user(user)
