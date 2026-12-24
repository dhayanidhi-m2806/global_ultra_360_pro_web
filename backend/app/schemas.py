from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class RegisterIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    phone: str = Field(default="", max_length=30)
    password: str = Field(min_length=8, max_length=128)

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str
    role: str
    blood_group: str
    model_config = ConfigDict(from_attributes=True)

class ContactIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    phone: str = Field(min_length=5, max_length=30)
    relationship_label: str = Field(default="Trusted contact", max_length=60)

class ContactOut(ContactIn):
    id: int
    model_config = ConfigDict(from_attributes=True)

class SosIn(BaseModel):
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    accuracy_m: float | None = Field(default=None, ge=0, le=100000)
    category: str = Field(default="personal_safety", max_length=40)
    message: str = Field(default="SOS emergency alert activated", max_length=1000)

class IncidentOut(BaseModel):
    id: int
    user_id: int
    user_name: str = ""
    user_phone: str = ""
    status: str
    category: str
    latitude: float | None
    longitude: float | None
    accuracy_m: float | None
    message: str
    admin_note: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class IncidentUpdate(BaseModel):
    status: str = Field(pattern="^(active|acknowledged|resolved|false_alarm)$")
    admin_note: str = Field(default="", max_length=2000)
