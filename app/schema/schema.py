from pydantic import BaseModel, EmailStr
from uuid import UUID
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: EmailStr
    password: str
    user_name: str
    designation: Optional[str] = None 

class UserCreate(UserBase):
    password: str
    
class UserUpdate(UserBase):
    password: str


class UserResponse(BaseModel):  
    id: UUID
    name: str
    email: EmailStr
    password: str
    user_name: str
    designation: Optional[str] = None

    class Config:
        from_attributes = True  