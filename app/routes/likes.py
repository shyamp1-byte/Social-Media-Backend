from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserPublic

from app.core.db import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.services import like as like_service

router = APIRouter(tags=["likes"])


@router.post("/posts/{post_id}/like", status_code=status.HTTP_201_CREATED)
def like_post(post_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        like_service.like_post(db=db, user_id=current_user.id, post_id=post_id)
        return {"liked": True}
    except ValueError as e:
        if str(e) == "POST_NOT_FOUND":
            raise HTTPException(status_code=404, detail="Post not found")
        if str(e) == "ALREADY_LIKED":
            raise HTTPException(status_code=409, detail="Already liked")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/posts/{post_id}/likes", response_model=list[UserPublic])
def list_likes(
    post_id: int,
    db: Session = Depends(get_db),
):
    try:
        return like_service.list_likers(db=db, post_id=post_id)
    except ValueError as e:
        if str(e) == "POST_NOT_FOUND":
            raise HTTPException(status_code=404, detail="Post not found")
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/posts/{post_id}/like", status_code=status.HTTP_204_NO_CONTENT)
def unlike_post(post_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        like_service.unlike_post(db=db, user_id=current_user.id, post_id=post_id)
    except ValueError as e:
        if str(e) == "NOT_LIKED":
            raise HTTPException(status_code=404, detail="Like not found")
        if str(e) == "POST_NOT_FOUND":
            raise HTTPException(status_code=404, detail="Post not found")
        raise HTTPException(status_code=400, detail=str(e))