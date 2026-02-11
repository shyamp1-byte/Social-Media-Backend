from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.schemas.comment import CommentCreate, CommentOut
from app.services import comment as comment_service

router = APIRouter(tags=["comments"])

@router.post("/posts/{post_id}/comments", response_model=CommentOut, status_code=status.HTTP_201_CREATED)
def create_comment(post_id: int, payload: CommentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        return comment_service.create_comment(db=db, post_id=post_id, author_id=current_user.id, content=payload.content)
    except ValueError as e:
        if str(e) == "POST_NOT_FOUND":
            raise HTTPException(status_code=404, detail="Post not found")
        if str(e) == "EMPTY":
            raise HTTPException(status_code=400, detail="Content cannot be empty")
        if str(e) == "TOO_LONG":
            raise HTTPException(status_code=400, detail="Content too long")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/posts/{post_id}/comments", response_model=list[CommentOut])
def list_comments(post_id: int, db: Session = Depends(get_db)):
    try:
        return comment_service.list_comments_for_post(db=db, post_id=post_id)
    except ValueError as e:
        if str(e) == "POST_NOT_FOUND":
            raise HTTPException(status_code=404, detail="Post not found")
        raise HTTPException(status_code=400, detail=str(e))