from fastapi import APIRouter
from fastapi.params import Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.database import SessionDep
from app.dependencies import get_current_user
from app.models import User
from app.schemas.AuthShemas import TokenShema, UserResponse, UserloginShema
from service.auth import AuthService



router = APIRouter(prefix= "/auth" , tags=["auth"])



@router.post("/register" , response_model= UserResponse , status_code=201)
async def register(session:SessionDep , user:UserloginShema):
    service = AuthService(session )
    return await service.register(user)
@router.post("/login" , response_model=TokenShema , status_code=200)
async def login(session : SessionDep , data: OAuth2PasswordRequestForm = Depends()):
    service = AuthService(session)
    return await service.login(data.username , data.password)


@router.get("/me" , response_model= UserResponse , )
async def get_me(user:User = Depends(get_current_user)):
    return user




