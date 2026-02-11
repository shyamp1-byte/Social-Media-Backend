from sqlalchemy.orm import Session
from app.models.like import Like
from app.models.user import User

def get_likers_for_post(db: Session, post_id: int):
    return (
        db.query(User)
        .join(Like, Like.user_id == User.id)
        .filter(Like.post_id == post_id)
        .all()
    )


def create_like(db: Session, user_id: int, post_id: int):
    like = Like(user_id=user_id, post_id=post_id)
    db.add(like)
    db.commit()
    db.refresh(like)
    return like


def delete_like(db: Session, user_id: int, post_id: int):
    like = (db.query(Like).filter(Like.user_id == user_id, Like.post_id == post_id).first())
    if like:
        db.delete(like)
        db.commit()


def get_like(db: Session, user_id: int, post_id: int):
    return (db.query(Like).filter(Like.user_id == user_id, Like.post_id == post_id).first())