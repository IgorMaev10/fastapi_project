from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class UserPasswordSchema(BaseModel):
    password: str = Field(min_length=8)

class UserBaseSchema(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(description="Email address")

class IDSchema(BaseModel):
    id: int = Field(gt=0)

class CreateUserSchema(UserPasswordSchema, UserBaseSchema):
    pass

class UserInfoSchema(UserBaseSchema):
    created_at: datetime
