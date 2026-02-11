from sqlalchemy.exc import IntegrityError

from app.repository import follow as follow_repo
from app.repository import user as user_repo


def follow_user(db, follower_id: int, followed_id: int):
    if follower_id == followed_id:
        raise ValueError("CANNOT_FOLLOW_SELF")

    target = user_repo.get_user_by_id(db=db, user_id=followed_id)
    if not target:
        raise ValueError("USER_NOT_FOUND")

    try:
        return follow_repo.create_follow(db=db, follower_id=follower_id, followed_id=followed_id)
    except IntegrityError:
        db.rollback()
        raise ValueError("ALREADY_FOLLOWING")

def unfollow_user(db, follower_id: int, followed_id: int):
    target = user_repo.get_user_by_id(db=db, user_id=followed_id)
    if not target:
        raise ValueError("USER_NOT_FOUND")

    follow_repo.delete_follow(db=db, follower_id=follower_id, followed_id=followed_id)

def list_followers(db, user_id: int):
    target = user_repo.get_user_by_id(db=db, user_id=user_id)
    if not target:
        raise ValueError("USER_NOT_FOUND")
    return follow_repo.get_followers(db=db, user_id=user_id)

def list_following(db, user_id: int):
    target = user_repo.get_user_by_id(db=db, user_id=user_id)
    if not target:
        raise ValueError("USER_NOT_FOUND")
    return follow_repo.get_following(db=db, user_id=user_id)