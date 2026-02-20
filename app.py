# Importing Library and module
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.db import Base, engine
from routes import userRoutes

# Initializing the dotenv
load_dotenv()

# It creates all the database tables defined by your SQLAlchemy models, if they don’t already exist.
Base.metadata.create_all(bind=engine)

# Getting all orgin and allowing them for access the backend
origins = os.getenv("ALLOWED_ORIGINS", "").split(",")

# Initializing the app from the FastAPI
app = FastAPI(title="FastAPI Application")


# Enable CORS./
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # List of frontend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Includeing the user routes
app.include_router(userRoutes.router)


# Optional root path
@app.get("/")
def root():
    return {"status": "success", "message": "Welcome to the FastAPI Bro!", "version": "1.0.0","developer":"Ravi Kumar Singh","github":"https://github.com/ravi7277rv"}
