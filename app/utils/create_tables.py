from app.core.db import Base, engine
from app.models.user import User
from app.models.post import Post
from app.models.comment import Comment
from app.models.like import Like
from app.models.follow import Follow

def main():
    Base.metadata.create_all(bind=engine)
    print("Tables created")

if __name__ == "__main__":
    main()