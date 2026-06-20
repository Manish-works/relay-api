from fastapi import APIRouter, Depends, HTTPException, status
from ..database import get_db
from ..schemas import *
from sqlalchemy.orm import Session
from .. import models, utils, oauth2

router = APIRouter(
    prefix="/vote",
    tags=["vote"]
)

@router.post("/")
def vote(vote: Vote, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    user_id = current_user.id
    post_id = vote.post_id
    direction = vote.direction
    grab_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if grab_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {post_id} doesn't exist")
    existing_vote = db.query(models.Vote).filter(models.Vote.user_id == current_user.id, models.Vote.post_id == vote.post_id).first()
    if existing_vote:
        if existing_vote.direction == direction:
            raise HTTPException(status_code=409, detail="You already voted this way")
        existing_vote.direction = vote.direction
        db.commit()
        return {"message": "Vote updated"}
    else:
        new_vote = models.Vote(user_id = user_id, post_id = post_id, direction = direction)
        db.add(new_vote)
        db.commit()
        return {"message": "Vote created"}