from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

users = {}

class RegisterRequest(BaseModel):
    email: str
    password: str

@router.post("/register")
def register(data: RegisterRequest):
    if data.email in users:
        raise HTTPException(status_code=400, detail="User already exists")
    users[data.email] = data.password
    return {"message": "User registered successfully"}

@router.post("/login")
def login(data: RegisterRequest):
    if users.get(data.email) != data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful"}
