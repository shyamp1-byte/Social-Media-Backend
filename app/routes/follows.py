from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.services import follow as follow_service

router = APIRouter(tags=["follows"])


@router.post("/{user_id}/follow", status_code=status.HTTP_201_CREATED)
def follow_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        follow_service.follow_user(db=db, follower_id=current_user.id, followed_id=user_id)
        return {"following": True}
    except ValueError as e:
        if str(e) == "USER_NOT_FOUND":
            raise HTTPException(status_code=404, detail="User not found")
        if str(e) == "CANNOT_FOLLOW_SELF":
            raise HTTPException(status_code=400, detail="Cannot follow yourself")
        if str(e) == "ALREADY_FOLLOWING":
            raise HTTPException(status_code=409, detail="Already following")
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}/follow", status_code=status.HTTP_204_NO_CONTENT)
def unfollow_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        follow_service.unfollow_user(db=db, follower_id=current_user.id, followed_id=user_id)
    except ValueError as e:
        if str(e) == "USER_NOT_FOUND":
            raise HTTPException(status_code=404, detail="User not found")
        raise HTTPException(status_code=400, detail=str(e))