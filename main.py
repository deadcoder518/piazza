from fastapi import FastAPI

import models
from database import engine
from routers import auth, posts

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router, prefix="/auth")

app.include_router(posts.router, prefix="/posts")

@app.get("/")
def home():
    return {"message": "Hello world!"}