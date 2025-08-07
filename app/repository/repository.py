from sqlalchemy.orm import Session
from app.models.model import User
from app.schema.schema import UserCreate, UserUpdate

def create_user(db: Session, user: UserCreate):
    db_user = User(name=user.name, email=user.email, password=user.password, user_name=user.user_name, designation=user.designation)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_all_users(db: Session):
    return db.query(User).all()

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def update_user_by_email(db: Session, email: str, user: UserUpdate):
    db_user = get_user_by_email(db, email)
    if db_user:
        db_user.name = user.name
        db_user.password = user.password
        db_user.user_name = user.user_name 
        db_user.designation = user.designation
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
    return db_user


def delete_user_by_email(db: Session, email: str):
    db_user = get_user_by_email(db, email)
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user
