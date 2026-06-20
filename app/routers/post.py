from fastapi import APIRouter, Depends, HTTPException, status
from ..database import get_db
from ..schemas import *
from sqlalchemy.orm import Session
from .. import models, oauth2

router = APIRouter(
  prefix="/posts",
  tags=["post"]
)


@router.post("/", response_model = PostOut, status_code=status.HTTP_201_CREATED)
def create_post(post_content: PostCreate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
  new_post = models.Post(**post_content.model_dump(), owner_id = current_user.id)
  db.add(new_post)
  db.commit()
  db.refresh(new_post)
  return new_post

@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_post(id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
  grab_post = db.query(models.Post).filter(models.Post.id == id)
  post = grab_post.first()
  if post is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} was not found")
  if post.owner_id != current_user.id:
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the Owner of the post can delete the post")
  grab_post.delete(synchronize_session=False)
  db.commit()
  return f"Post with id {id} was sucessfully deleted"

@router.get("/", response_model=list[PostOut])
def get_all_posts(db: Session = Depends(get_db), limit: int = 10, skip: int = 0, search: Optional[str] = ""):
  all_posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
  return all_posts

@router.get("/{id}", response_model=PostOut)
def get_one_post(id: int, db: Session = Depends(get_db)):
  post = db.query(models.Post).filter(models.Post.id == id).first()
  if post is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"The post with post id {id} does not exist")
  return post