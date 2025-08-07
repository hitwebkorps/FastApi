from sqlalchemy.orm import Session
from app.schema.schema import UserCreate, UserUpdate
import app.repository.repository as repo
from app.models.model import User

def create_user_service(db: Session, user: UserCreate):
    return repo.create_user(db, user)

def get_all_users_service(db: Session):
    users = db.query(User).all()
    for user in users:
        if user.user_name is None:
            user.user_name = "Unknown"
        if user.designation is None:
            user.designation = "Unknown" 
    return users

def get_user_service(db: Session, email: str):
    return repo.get_user_by_email(db, email)

def update_user_service(db: Session, email: str, user: UserUpdate):
    return repo.update_user_by_email(db, email, user)

def delete_user_service(db: Session, email: str):
    return repo.delete_user_by_email(db, email)
