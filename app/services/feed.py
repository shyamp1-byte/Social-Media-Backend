from app.repository import feed as feed_repo


def get_following_feed(db, current_user_id: int):
    return feed_repo.get_followed_posts(db=db, user_id=current_user_id)


def get_explore_feed(db):
    return feed_repo.get_global_feed(db=db)