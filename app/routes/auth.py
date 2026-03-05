from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi import Response
from app.schemas.auth import LoginRequest, TokenResponse

from app.services.auth import login_user
from app.core.db import get_db
from app.schemas.auth import RegisterRequest
from app.schemas.user import UserPublic
from app.services.user import register_user
from app.middleware.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    try:
        user = register_user(
            db=db,
            username=payload.username,
            email=payload.email,
            password=payload.password,
        )
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, response: Response, db: Session = Depends(get_db)):
    try:
        token = login_user(db=db, email=payload.email, password=payload.password)
        response.set_cookie(
            key="access_token",
            value=token,
            httponly=True,
            samesite="lax",
        )
        return {"access_token": token, "token_type": "bearer"}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    
# Proof that auth middleware (extract cookie, decode JWT, load user) is working
@router.get("/me", response_model=UserPublic)
async def me(current_user: User = Depends(get_current_user)):
    return current_user


@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie(key="access_token", path="/")
    return {"message": "logged out"}