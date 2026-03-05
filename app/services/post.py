from sqlalchemy.orm import Session
# Service calls repository to talk to the database
from app.repository import post as post_repo
from app.models.post import Post

def create_post(db: Session, author_id: int, content: str) -> Post:
    content = (content or "").strip()
    if not content:
        raise ValueError("Content cannot be empty")
    if len(content) > 5000:
        raise ValueError("Content too long")
    # Repository call
    return post_repo.create_post(db=db, author_id=author_id, content=content)

def list_posts(db: Session, limit: int = 50, offset: int = 0):
    if limit < 1 or limit > 100:
        raise ValueError("INVALID_LIMIT")
    if offset < 0:
        raise ValueError("INVALID_OFFSET")
    return post_repo.list_posts(db=db, limit=limit, offset=offset)

def get_post(db: Session, post_id: int) -> Post | None:
    return post_repo.get_post_by_id(db=db, post_id=post_id)

def list_user_posts(db, user_id: int):
    return post_repo.get_posts_by_user(db=db, user_id=user_id)

def delete_post(db, post_id: int, current_user_id: int):
    post = post_repo.get_post_by_id(db=db, post_id=post_id)
    if not post:
        raise ValueError("NOT_FOUND")
    if post.author_id != current_user_id:
        raise ValueError("FORBIDDEN")
    post_repo.delete_post(db=db, post=post)