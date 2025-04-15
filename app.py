# app.py
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import userRoutes

load_dotenv()

origins = os.getenv("ALLOWED_ORIGINS", "").split(",")

app = FastAPI(title="FastAPI Application")


# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # List of frontend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include all routes
app.include_router(userRoutes.router)


# Optional root path
@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI App"}
