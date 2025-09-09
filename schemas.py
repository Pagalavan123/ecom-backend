from pydantic import BaseModel, EmailStr
from typing import Optional

# Schema for creating a new user (input)
class UserCreate(BaseModel):
    cust_name: str
    cust_mail: EmailStr
    cust_mobile: str
    cust_password: str

# Schema for displaying user data (output)
class UserOut(BaseModel):
    cust_id: int
    cust_name: str
    cust_mail: EmailStr
    cust_mobile: str

    class Config:
        from_attributes = True  # Enables ORM -> Pydantic conversion

# Schema for user login
class UserLogin(BaseModel):
    cust_mail: EmailStr
    cust_password: str
