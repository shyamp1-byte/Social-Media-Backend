from sqlalchemy.orm import Session
from app.models.post import Post


def create_post(db: Session, author_id: int, content: str) -> Post:
    post = Post(author_id=author_id, content=content)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def get_post_by_id(db: Session, post_id: int) -> Post | None:
    return db.query(Post).filter(Post.id == post_id).first()


def get_posts_by_user(db: Session, user_id: int):
    return db.query(Post).filter(Post.author_id == user_id).all()

def delete_post(db: Session, post: Post) -> None:
    db.delete(post)
    db.commit()