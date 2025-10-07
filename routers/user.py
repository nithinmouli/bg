from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from schema import Users
from models import UserCreate, UserResponse

router = APIRouter(prefix="/user", tags=["user"])

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(Users).filter(Users.mail == user.mail).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    db_user = Users(
        mail=user.mail,
        username=user.username,
        age=user.age,
        firstName=user.firstName,
        lastName=user.lastName,
        middleName=user.middleName,
        Salary=user.Salary
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: str, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

        