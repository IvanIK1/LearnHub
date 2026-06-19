from pydantic import EmailStr, Field
from pydantic import BaseModel
from pydantic import ConfigDict

from app.models import Role



class UserloginShema(BaseModel):
    name : str 
    email : EmailStr
    password : str = Field(max_length=100, min_length=8 )
    role : Role
   



class UserAuthShema(BaseModel):
    email : EmailStr
    password : str


class TokenShema(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    
    id: int
    email: EmailStr
    name: str
    model_config = ConfigDict(from_attributes=True)