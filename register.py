from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import List

app = FastAPI()

# In-memory store for registered users
registered_users = []

class RegisterUser(BaseModel):
    username: str
    email: EmailStr               # Pydantic's EmailStr ensures valid email format
    password: str = Field(..., min_length=8)  # Minimum 8 chars

class RegisteredUserOut(BaseModel):
    username: str
    email: EmailStr

@app.post("/register", response_model=RegisteredUserOut)
def register_user(user: RegisterUser):
    # (Optionally, check if username or email already registered)
    for u in registered_users:
        if u['username'] == user.username:
            raise HTTPException(status_code=400, detail="Username already registered")
        if u['email'] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")

    user_data = {
        "username": user.username,
        "email": user.email,
        # Do not return password!
    }
    registered_users.append(user_data)
    return user_data

# Bonus: List all registered users (no passwords)
@app.get("/users", response_model=List[RegisteredUserOut])
def list_users():
    return registered_users