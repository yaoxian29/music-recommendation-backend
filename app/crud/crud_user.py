# app/crud/crud_user.py
from typing import List
from sqlmodel import Session, select
from app.model import UserSongPlay


def get_user_history(db: Session, user_id: str) -> List[str]:
    """Get user listening history song_ids"""
    statement = (
        select(UserSongPlay.song_id)
        .where(UserSongPlay.user_id == user_id)
    )
    songs = db.exec(statement).all()
    return list(songs)


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[str]:
    """Get all users with pagination"""
    statement = (
        select(UserSongPlay.user_id)
        .distinct()
        .offset(skip)
        .limit(limit)
    )
    users = db.exec(statement).all()
    return list(users)