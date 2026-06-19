

from fastapi import HTTPException

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from app.database import SessionDep
from app.models import Role, User
from service.auth import  decode_token



OAuth2  = OAuth2PasswordBearer(tokenUrl="/auth/login")



async def get_current_user(session : SessionDep , token:str = Depends(OAuth2) ):
      
    credentials_exception = HTTPException(
    status_code=401,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},)
    try:
     payload = decode_token(token)
     user_id = payload.get("sub")
     user = await session.get(User, int(user_id))
     if not user:
        raise credentials_exception
    except: 
       raise credentials_exception
    
    return user


async def is_instructor(user : User = Depends(get_current_user)):
   if user.role != "instructor" :
      raise HTTPException(status_code=403 , detail="You are not instructor")
   return user


async def is_admin(user: User = Depends(get_current_user)):
   if user.role != Role.admin:
      raise HTTPException(status_code=403, detail="You are not admin")
   return user

