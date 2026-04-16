from pydantic import BaseModel



class UserCreate(BaseModel):
    email:str
    password:str


class UserResponse(BaseModel):
    email:str
    is_active:bool


class UserLogin(BaseModel):
    email:str
    password:str

