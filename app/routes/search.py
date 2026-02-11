from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.post import PostOut
from app.services import search as search_service

router = APIRouter(prefix="/search", tags=["search"])


@router.get("/posts", response_model=list[PostOut])
def search_posts(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    try:
        return search_service.search_posts(db=db, q=q)
    except ValueError as e:
        if str(e) == "EMPTY_QUERY":
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        if str(e) == "QUERY_TOO_LONG":
            raise HTTPException(status_code=400, detail="Query too long")
        raise HTTPException(status_code=400, detail=str(e))