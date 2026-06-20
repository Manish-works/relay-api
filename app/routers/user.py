from fastapi import APIRouter, Depends, HTTPException, status
from ..database import get_db
from ..schemas import *
from sqlalchemy.orm import Session
from .. import models, utils, oauth2

router = APIRouter(
    prefix="/users",
    tags=["users"]
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model= UserOut)
def create_user(credentials: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == credentials.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f'User with email Id {credentials.email} already has an existing account')
    hashed_password = utils.hash_pwd(credentials.password)
    credentials.password = hashed_password
    new_user = models.User(**credentials.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.delete("/{id}")
def delete_user(id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    if current_user.id != id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Only the owner can delete their id")
    grab_user = db.query(models.User).filter(models.User.id == id)
    grab_user.delete(synchronize_session=False)
    db.commit()
    return f"The user with id {id} has been deleted"

@router.get("/{id}", response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    grab_user = db.query(models.User).filter(models.User.id == id)
    user = grab_user.first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"The user with user id {id} does not exist")
    return user
    

