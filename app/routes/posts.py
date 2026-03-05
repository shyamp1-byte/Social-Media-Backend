from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.post import PostCreate, PostOut
from app.services import post as post_service
from app.middleware.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_post(payload: PostCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        post = post_service.create_post(db=db, author_id=current_user.id, content=payload.content)
        return post
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("", response_model=list[PostOut])
def list_posts(
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    try:
        return post_service.list_posts(db=db, limit=limit, offset=offset)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{post_id}", response_model=PostOut)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = post_service.get_post(db=db, post_id=post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.delete("/{post_id}", status_code=204)
def delete_post(post_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        post_service.delete_post(db=db, post_id=post_id, current_user_id=current_user.id)
    except ValueError as e:
        if str(e) == "NOT_FOUND":
            raise HTTPException(status_code=404, detail="Post not found")
        if str(e) == "FORBIDDEN":
            raise HTTPException(status_code=403, detail="Not allowed")
        raise HTTPException(status_code=400, detail=str(e))