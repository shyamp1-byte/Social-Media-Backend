from sqlalchemy.orm import Session

# Service calls repository to talk to the database
from app.repository import user as user_repo
from app.utils.hashing import hash_password


def register_user(db: Session, username: str, email: str, password: str):
    existing_email = user_repo.get_user_by_email(db, email)
    if existing_email:
        raise ValueError("Email already registered")

    existing_username = user_repo.get_user_by_username(db, username)
    if existing_username:
        raise ValueError("Username already taken")

    password_hash = hash_password(password)

    return user_repo.create_user(
        db=db,
        username=username,
        email=email,
        password_hash=password_hash,
    )