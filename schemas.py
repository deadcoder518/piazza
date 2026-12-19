from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

## ------------------- AUTH SCHEMAS -------------------------

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=6)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    model_config = ConfigDict(from_attributes=True)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

## -------------------  POSTS SCHEMAS -------------------------

class PostCreate(BaseModel):
    title: str = Field(min_length=2, max_length=50)
    body: str = Field(min_length=3)
    topics: list[str]
    expires_at: datetime

class PostResponse(BaseModel):
    id: int
    title: str
    body: str
    topics: list[str]
    created_at: datetime
    status: str
    expires_at: datetime

    model_config = ConfigDict(from_attributes=True)