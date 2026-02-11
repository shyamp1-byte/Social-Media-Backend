from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserPublic

from app.core.db import get_db
from app.schemas.post import PostOut
from app.services import post as post_service
from app.services import follow as follow_service

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/{user_id}/posts", response_model=list[PostOut])
def get_user_posts(
    user_id: int,
    db: Session = Depends(get_db),
):
    return post_service.list_user_posts(db=db, user_id=user_id)

@router.get("/{user_id}/followers", response_model=list[UserPublic])
def get_followers(user_id: int, db: Session = Depends(get_db)):
    try:
        return follow_service.list_followers(db=db, user_id=user_id)
    except ValueError as e:
        if str(e) == "USER_NOT_FOUND":
            raise HTTPException(status_code=404, detail="User not found")
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}/following", response_model=list[UserPublic])
def get_following(user_id: int, db: Session = Depends(get_db)):
    try:
        return follow_service.list_following(db=db, user_id=user_id)
    except ValueError as e:
        if str(e) == "USER_NOT_FOUND":
            raise HTTPException(status_code=404, detail="User not found")
        raise HTTPException(status_code=400, detail=str(e))