# Social Media Backend (FastAPI)

A social media backend API built with FastAPI using a layered architecture.

## Features
- Authentication (register, login, logout, /auth/me)
- Posts, comments, likes, and follows
- Feed and explore endpoints
- Search functionality
- Dataset ingest pipeline using HuggingFace
- PostgreSQL + SQLAlchemy

## Run locally
```bash
uvicorn app.main:app --reload
