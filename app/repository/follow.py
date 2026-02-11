from sqlalchemy.orm import Session
from app.models.follow import Follow
from app.models.user import User

def get_followers(db: Session, user_id: int):
    return (db.query(User).join(Follow, Follow.follower_id == User.id).filter(Follow.followed_id == user_id).all())

def get_following(db: Session, user_id: int):
    return (db.query(User).join(Follow, Follow.followed_id == User.id).filter(Follow.follower_id == user_id).all())


def create_follow(db: Session, follower_id: int, followed_id: int):
    follow = Follow(follower_id=follower_id, followed_id=followed_id)
    db.add(follow)
    db.commit()
    db.refresh(follow)
    return follow


def delete_follow(db: Session, follower_id: int, followed_id: int):
    follow = (db.query(Follow).filter(Follow.follower_id == follower_id, Follow.followed_id == followed_id).first())
    if follow:
        db.delete(follow)
        db.commit()


def get_follow(db: Session, follower_id: int, followed_id: int):
    return (db.query(Follow).filter(Follow.follower_id == follower_id, Follow.followed_id == followed_id).first())