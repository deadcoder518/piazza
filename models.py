from sqlalchemy import JSON, Column, Date, ForeignKey, Integer, String, ARRAY

from database import Base

## ------------------- AUTH MODELS -------------------------

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, nullable=False)

    email = Column(String, unique=True, index=True, nullable=False)

    hashed_password = Column(String, nullable=False)

## ------------------- POSTS MODELS ------------------------

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)

    author_id = Column(Integer)

    title = Column(String, unique=True, nullable=False)

    body = Column(String, nullable=False)

    topics = Column(JSON, default=list)

    created_at = Column(Date)

    status = Column(String, nullable=False)

    expires_at = Column(Date)