# main.py

from fastapi import FastAPI
from pydantic import BaseModel

class LoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Hello, World! Your FastAPI is working!"}

@app.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    # Implement the validation logic
    if request.email == "test@example.com" and request.password == "123456":
        return {"success": True, "message": "Login successful"}
    else:
        return {"success": False, "message": "Invalid credentials"}