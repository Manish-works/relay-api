from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int

class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    private: bool = False

class PostOut(PostCreate):
    id: int
    published_at: datetime

class TokenData(BaseModel):
    id: Optional[int] = None

class Vote(BaseModel):
    post_id: int
    direction: Literal[1, -1]

class CommentCreate(BaseModel):
    post_id: int
    content: str

class CommentUpdate(BaseModel):
    content: str

class CommentOut(BaseModel):
    id: int
    content: str
    user_id: int
    post_id: int

    class Config:
        from_attributes = True