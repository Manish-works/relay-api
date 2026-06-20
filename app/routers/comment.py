from fastapi import APIRouter, Depends, HTTPException, status
from ..database import get_db
from ..schemas import *
from sqlalchemy.orm import Session
from .. import models, utils, oauth2

router = APIRouter(
    prefix="/comment",
    tags=["comment"]
)

@router.post("/")
def comment(comment: CommentCreate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    user_id = current_user.id
    post_id = comment.post_id
    grab_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if grab_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {post_id} doesn't exist")
    new_comment = models.Comment(content = comment.content, user_id = user_id, post_id = post_id)
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment

@router.get("/{id}", response_model=list[CommentOut])
def get_comment(id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"The post with id {id} doesn't exist")
    comments = db.query(models.Comment).filter(models.Comment.post_id == id).all()
    return comments

@router.delete("/{id}")
def delete_comment(id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    comment = db.query(models.Comment).filter(models.Comment.id == id).first()
    if comment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Comment with id {id} was not found")
    if comment.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the owner of the comment can delete the comment")
    db.delete(comment)
    db.commit()

@router.put("/{id}")
def update_comment(id: int, comment_update: CommentUpdate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    comment = db.query(models.Comment).filter(models.Comment.id == id).first()
    if comment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Comment with id {id} was not found")
    if comment.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the owner of the comment can update the comment")
    comment.content = comment_update.content
    db.commit()
    db.refresh(comment)
    return comment
