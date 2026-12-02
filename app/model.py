# app/model.py
from sqlmodel import SQLModel, Field, Relationship, Session
from typing import List, Optional

# 定義 Artist 資料表模型
class Artist(SQLModel, table=True):
    __tablename__ = "artists"
    artist_id: str = Field(primary_key=True)
    artist_name: str
    artist_hotttnesss: float
    songs: List["Song"] = Relationship(back_populates="artist")

# 定義 Song 資料表模型
class Song(SQLModel, table=True):
    __tablename__ = "songs"
    song_id: str = Field(primary_key=True)
    song_title: str = Field(index=True)
    artist_id: str = Field(foreign_key="artists.artist_id")
    song_hotttnesss: Optional[float] = Field(default=None)
    year: Optional[int] = Field(default=None)
    artist: Optional["Artist"] = Relationship(back_populates="songs")
    audio_features: Optional["AudioFeatures"] = Relationship(back_populates="song", sa_relationship_kwargs={"uselist": False})

# 定義 AudioFeatures 資料表模型
class AudioFeatures(SQLModel, table=True):
    __tablename__ = "audio_features"
    song_id: str = Field(foreign_key="songs.song_id", primary_key=True)
    danceability: float
    energy: float
    key: int
    loudness: float
    tempo: float
    song: Optional["Song"] = Relationship(back_populates="audio_features")

# 在 app/model.py 結尾處補上這一段：

# 定義使用者聽歌紀錄模型
class UserSongPlay(SQLModel, table=True):
    __tablename__ = "user_song_play"

    user_id: str = Field(primary_key=True, index=True)
    song_id: str = Field(primary_key=True, index=True)
    play_count: Optional[int] = Field(default=None)