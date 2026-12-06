from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr, Field

from modules.auth import register_user, authenticate_user
from modules.token_auth import create_access_token
from modules.auth_dependency import get_current_user

router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


class RegisterRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)


# User Registration
@router.post("/register")
async def register(request: RegisterRequest):

    result = register_user(
        request.full_name,
        str(request.email),
        request.password
    )

    if result["status"] == "error":
        raise HTTPException(
            status_code=400,
            detail=result["message"]
        )

    return {
        "status": "success",
        "message": "Account created successfully!"
    }


# User Login
@router.post("/login")
async def login(request: LoginRequest):

    user = authenticate_user(
        str(request.email),
        request.password
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password."
        )

    access_token = create_access_token({
        "sub": str(user["id"]),
        "email": user["email"]
    })

    return {
        "status": "success",
        "message": "Login successful!",
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }


# Protected User Profile
@router.get("/profile")
async def get_profile(
    current_user: dict = Depends(get_current_user)
):

    return {
        "status": "success",
        "message": "Authenticated user profile",
        "user_id": current_user["sub"],
        "email": current_user["email"]
    }