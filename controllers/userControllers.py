# Importing the Libraries and modules
import bcrypt
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models.userModels import User
from schemas.userSchema import LoginUser, UserCreate


# Defining the Register User Controllers
def register_user(db: Session, user: UserCreate):
    # check if user exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400, detail="User already registered with this email-Id"
        )

    # Hash password
    hashed_password = bcrypt.hashpw(
        user.password.encode("utf-8"), bcrypt.gensalt()
    ).decode("utf-8")

    # Create new user
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        date_of_birth=user.date_of_birth,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login(db: Session, user: LoginUser):
    """
    Authenticate a user using their email and password.
    """
    # Find the user by email
    existing_user = db.query(User).filter(User.email == user.email).first()
    if not existing_user:
        raise HTTPException(status_code=404, detail="Invalid email or password")

    # Check the password
    if not bcrypt.checkpw(
        user.password.encode("utf-8"), existing_user.password_hash.encode("utf-8")
    ):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Optionally, check if user is active or verified if required
    # if not existing_user.is_active:
    #     raise HTTPException(status_code=403, detail="User account is not active.")

    return existing_user
