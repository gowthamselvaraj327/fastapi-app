from fastapi import APIRouter, Response, status, HTTPException, Depends
from ..schemas import UserCreate, UserOut
from ..database import engine, get_db
from .. import models
from ..utils import password_hash
from sqlalchemy.orm import Session

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserOut)
def create_users(user: UserCreate, db: Session = Depends(get_db)):
    hashed_password = password_hash(user.password)
    user.password = hashed_password
    new_user = models.User(**user.model_dump())
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as Err:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Something went wrong",
        )


@router.get("/{id}", response_model=UserOut)
def get_users(id, db: Session = Depends(get_db)):
    user_data = db.query(models.User).filter(models.User.id == id).first()
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id={id} not found"
        )
    return user_data
