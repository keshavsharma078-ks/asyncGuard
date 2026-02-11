from typing import Optional
from pydantic import BaseModel, EmailStr
class SignupRequest(BaseModel):
    email:EmailStr
    password:str
class SignupResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    org_id: Optional[int] = None
class LoginRequest(BaseModel):
    email:EmailStr
    password:str
