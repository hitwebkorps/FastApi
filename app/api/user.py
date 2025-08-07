from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schema.schema import UserCreate, UserUpdate, UserResponse
from app.services import service
from app.database.database import SessionLocal

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return service.create_user_service(db, user)

@app.get("/")
def welcome():
    return {"message": "Welcome to the User API!"}

@app.get("/users", response_model=List[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    return service.get_all_users_service(db)

@app.get("/{user_email}", response_model=UserResponse)
def get_user(user_email: str, db: Session = Depends(get_db)):
    user = service.get_user_service(db, user_email)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/{user_email}", response_model=UserResponse)
def update_user(user_email: str, user: UserUpdate, db: Session = Depends(get_db)):
    updated_user = service.update_user_service(db, user_email, user)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@app.delete("/{user_email}")
def delete_user(user_email: str, db: Session = Depends(get_db)):
    deleted_user = service.delete_user_service(db, user_email)
    if not deleted_user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
