from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes import posts
from app.routes import users
from app.routes import comments
from app.routes import likes
from app.routes import follows
from app.routes import feed
from app.routes import search
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Social Media API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(posts.router)
app.include_router(users.router)
app.include_router(comments.router)
app.include_router(likes.router)
app.include_router(follows.router)
app.include_router(feed.router)
app.include_router(search.router)

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/health")
def health():
    return {"status": "ok"}