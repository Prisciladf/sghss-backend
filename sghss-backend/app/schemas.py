from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

class PatientBase(BaseModel):
    name: str = Field(..., max_length=200)
    email: Optional[EmailStr]
    cpf: Optional[str]
    phone: Optional[str]
    address: Optional[str]
    consent_lgpd: Optional[bool] = False

class PatientCreate(PatientBase):
    pass

class PatientRead(PatientBase):
    id: str
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None

class UserCreate(BaseModel):
    username: str
    password: str
    role: str
