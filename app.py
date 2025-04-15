# app.py
from fastapi import FastAPI

from routes import userRoutes

app = FastAPI(title="FastAPI Application")

# Include all routes
app.include_router(userRoutes.router)


# Optional root path
@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI App"}
