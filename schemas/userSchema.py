# Importing the Libraries and modules
from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


# Defining the Schema for creating a User
class UserCreate(BaseModel):
    username: str = Field(..., max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)
    first_name: Optional[str] = Field(None, max_length=50)
    last_name: Optional[str] = Field(None, max_length=50)
    date_of_birth: Optional[date]

    class Config:
        from_attributes = True


"""This line above "from_attributes = True" inside your Pydantic schema’s Config class tells Pydantic: 
“Hey, when you're trying to create this schema from an object (like a SQLAlchemy model), 
read the values directly from the model’s attributes."""


# Defining a schema for Response to the client of user data
class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    first_name: Optional[str]
    last_name: Optional[str]
    date_of_birth: Optional[date]
    role: str
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Defining a Schema for User Updation
class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(None, max_length=50)
    last_name: Optional[str] = Field(None, max_length=50)
    date_of_birth: Optional[date]
    is_active: Optional[bool]
    is_verified: Optional[bool]

    class Config:
        from_attributes = True


class LoginUser(BaseModel):
    email: EmailStr
    password: str
