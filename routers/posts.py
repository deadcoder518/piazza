from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models
import schemas
from utils.security import get_current_user
from database import get_db
from utils.topics import validate_new_post_topics

router = APIRouter()

@router.get("/")
def get_posts(current_user: models.User = Depends(get_current_user)):
    return {
        "message": "TODO"
    }

@router.post("/", response_model=schemas.PostResponse, status_code=201)
def create_post(post_data: schemas.PostCreate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not validate_new_post_topics(post_data.topics):
        raise HTTPException(status_code=422)
    
    post = models.Post(
        author_id=current_user.id,
        title=post_data.title,
        body=post_data.body,
        topics=post_data.topics,
        created_at=datetime.now(),
        status="Live",
        expires_at=post_data.expires_at
    )

    try:
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Post already exists")
