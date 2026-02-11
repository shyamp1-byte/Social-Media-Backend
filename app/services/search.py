from app.repository import search as search_repo


def search_posts(db, q: str):
    q = (q or "").strip()
    if not q:
        raise ValueError("EMPTY_QUERY")
    if len(q) > 200:
        raise ValueError("QUERY_TOO_LONG")
    return search_repo.search_posts(db=db, q=q)