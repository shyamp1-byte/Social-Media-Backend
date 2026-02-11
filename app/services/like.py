from sqlalchemy.exc import IntegrityError

from app.repository import like as like_repo
from app.repository import post as post_repo

def list_likers(db, post_id: int):
    post = post_repo.get_post_by_id(db=db, post_id=post_id)
    if not post:
        raise ValueError("POST_NOT_FOUND")
    return like_repo.get_likers_for_post(db=db, post_id=post_id)

def like_post(db, user_id: int, post_id: int):
    post = post_repo.get_post_by_id(db=db, post_id=post_id)
    if not post:
        raise ValueError("POST_NOT_FOUND")

    try:
        return like_repo.create_like(db=db, user_id=user_id, post_id=post_id)
    except IntegrityError:
        db.rollback()
        raise ValueError("ALREADY_LIKED")


def unlike_post(db, user_id: int, post_id: int):
    post = post_repo.get_post_by_id(db=db, post_id=post_id)
    if not post:
        raise ValueError("POST_NOT_FOUND")
    
    existing = like_repo.get_like(db=db, user_id=user_id, post_id=post_id)
    if not existing:
        raise ValueError("NOT_LIKED")

    like_repo.delete_like(db=db, user_id=user_id, post_id=post_id)