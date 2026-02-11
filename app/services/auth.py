from sqlalchemy.orm import Session
# Service calls repository to talk to the database
from app.repository import user as user_repo
from app.utils.hashing import verify_password
from app.utils.security import create_access_token


def login_user(db: Session, email: str, password: str):
    user = user_repo.get_user_by_email(db, email)
    if not user:
        raise ValueError("Invalid credentials")

    if not verify_password(password, user.password_hash):
        raise ValueError("Invalid credentials")

    token = create_access_token(str(user.id))
    return token