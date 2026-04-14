from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRegister(BaseModel):
    name:     str
    email:    EmailStr
    mobile:   Optional[str] = None
    password: str

class UserLogin(BaseModel):
    email:    EmailStr
    password: str

class UserOut(BaseModel):
    id:       int
    name:     str
    email:    str
    is_admin: bool

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type:   str
