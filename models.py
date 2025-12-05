from pydantic import BaseModel, EmailStr

class LoginUser(BaseModel):
    username: str
    password: str

class CreateUser(BaseModel):
    username: str
    password: str
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        orm_mode = True