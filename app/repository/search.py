from sqlalchemy.orm import Session
from app.models.post import Post


def search_posts(db: Session, q: str):
    pattern = f"%{q}%"
    return (
        db.query(Post)
        .filter(Post.content.ilike(pattern))
        .order_by(Post.created_at.desc())
        .all()
    )