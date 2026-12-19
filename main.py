from fastapi import FastAPI
from fastapi_swagger_ui_theme import setup_swagger_ui_theme

import models
from database import engine
from routers import auth, posts

models.Base.metadata.create_all(bind=engine)

app = FastAPI(docs_url=None)

setup_swagger_ui_theme(app, docs_path="/docs")

app.include_router(auth.router, prefix="/auth")

app.include_router(posts.router, prefix="/posts")

@app.get("/")
def home():
    return {"message": "Hello world!"}