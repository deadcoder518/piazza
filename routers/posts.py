from fastapi import APIRouter, Depends

import models
from utils.security import get_current_user

router = APIRouter()

@router.get("/")
def get_posts(current_user: models.User = Depends(get_current_user)):
    return {
        "message": "TODO"
    }