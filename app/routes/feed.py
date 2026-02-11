from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.schemas.post import PostOut
from app.services import feed as feed_service

router = APIRouter(prefix="/feed", tags=["feed"])


@router.get("", response_model=list[PostOut])
def following_feed(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return feed_service.get_following_feed(db=db, current_user_id=current_user.id)


@router.get("/explore", response_model=list[PostOut])
def explore_feed(
    db: Session = Depends(get_db),
):
    return feed_service.get_explore_feed(db=db)