# routes/user_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from controllers.userControllers import register_user
from database.db import SessionLocal
from schemas.userSchema import UserCreate, UserOut, UserUpdate

# Initializing the router with the APIRouter for the user with the prefix = 'users' and tags = 'Users'
router = APIRouter(prefix="/users", tags=["Users"])


"""
This function is a FastAPI dependency that:
    1.Creates a new database session using SessionLocal()
    2.Yields the session to the route (like passing it in)
    3.Closes the session automatically when the request is done (even if there's an error)
"""


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Below is the working of this router
@router.post("/register", response_model=UserOut)
def register(user: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, user)


"""
A).@router.post("/register", response_model=UserOut) :- 
    1).Registers a POST route at /register
    2).response_model=UserOut means:-
        i).The response will be validated and serialized using the UserOut Pydantic schema
        ii).This prevents things like password from leaking out in the response
B).def register(user: UserCreate, db: Session = Depends(get_db)) :-
    1).This function will run when someone hits the /register endpoint
    2).Parameters:-
        i).user: UserCreate: FastAPI will automatically parse and validate the JSON body into this Pydantic model
        ii).db: Session = Depends(get_db): FastAPI uses your get_db() dependency to provide a working database session
"""
