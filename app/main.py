from fastapi import FastAPI
from .routers import user, auth, post, vote, comment
from app import models
from app.database import init_db

client = FastAPI()
#init_db() #Alembic got this lil bro

client.include_router(user.router)
client.include_router(auth.router)
client.include_router(post.router)
client.include_router(vote.router)
client.include_router(comment.router)


@client.get("/")
def hello():
    return "hello"