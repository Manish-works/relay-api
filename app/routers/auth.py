from fastapi import APIRouter, Depends, HTTPException, status
from .. import schemas, models, utils, oauth2
from sqlalchemy.orm import Session
from ..database import get_db


router = APIRouter(
    prefix="/login",
    tags=["login"]
)

@router.post("/")
def login(credentials: schemas.UserCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == credentials.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Invalid Credentials")
    if utils.verify_pwd(credentials.password, user.password):
        access_token = oauth2.create_access_token({"user_id" : user.id})
        return {"access_token": access_token,
        "token_type": "bearer"}
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credentials are invalid")