from sqlalchemy.orm import Session
from app.models.post import Post
from app.models.follow import Follow


def get_followed_posts(db: Session, user_id: int):
    return (db.query(Post).join(Follow, Follow.followed_id == Post.author_id).filter(Follow.follower_id == user_id).order_by(Post.created_at.desc()).all())


def get_global_feed(db: Session):
    return (db.query(Post).order_by(Post.created_at.desc()).all())