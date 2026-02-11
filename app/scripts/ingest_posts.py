from datasets import load_dataset
from itertools import islice
from sqlalchemy.orm import Session

from app.core.db import SessionLocal
from app.models.post import Post
from app.models.user import User

DATASET_NAME = "Exorde/exorde-social-media-december-2024-week1"
DEFAULT_AUTHOR_ID = 1
MAX_ROWS = 50


def pick_content(item: dict) -> str:
    v = item.get("original_text")
    if isinstance(v, str) and v.strip():
        return v.strip()
    return ""


def run():
    db: Session = SessionLocal()
    try:
        rows = load_dataset(DATASET_NAME, split="train", streaming=True)

        inserted = 0
        for i, item in enumerate(islice(rows, 5000), start=1):
            if i % 50 == 0:
                print(f"read {i} rows... inserted={inserted}")

            content = pick_content(item)
            if not content:
                continue

            db.add(Post(author_id=DEFAULT_AUTHOR_ID, content=content))
            inserted += 1

            if inserted % 10 == 0:
                db.commit()
                print(f"committed inserted={inserted}")

            if inserted >= MAX_ROWS:
                break

        db.commit()
        print(f"done inserted={inserted}")
    finally:
        db.close()


if __name__ == "__main__":
    run()