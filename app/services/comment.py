from app.repository import comment as comment_repo
from app.repository import post as post_repo


def create_comment(db, post_id: int, author_id: int, content: str):
    post = post_repo.get_post_by_id(db=db, post_id=post_id)
    if not post:
        raise ValueError("POST_NOT_FOUND")

    content = (content or "").strip()
    if not content:
        raise ValueError("EMPTY")
    if len(content) > 2000:
        raise ValueError("TOO_LONG")

    return comment_repo.create_comment(db=db, post_id=post_id, author_id=author_id, content=content)


def list_comments_for_post(db, post_id: int):
    post = post_repo.get_post_by_id(db=db, post_id=post_id)
    if not post:
        raise ValueError("POST_NOT_FOUND")
    return comment_repo.get_comments_by_post(db=db, post_id=post_id)