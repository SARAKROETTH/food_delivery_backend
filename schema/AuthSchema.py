from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID


class SendOtpRequest(BaseModel):
    phone_number: str
    code_country: str


class VerifyOtpRequest(BaseModel):
    phone_number: str
    code: str


class UserResponse(BaseModel):
    id: UUID
    name: str
    phone_number: str
    code_country: str
    email_bind: Optional[str] = None
    image_url: Optional[str] = None
    roles: List[str] = []


class LoginData(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class LoginResponse(BaseModel):
    success: bool
    message: str
    data: LoginData