from datetime import datetime, timedelta, timezone
from jose import jwt
from fastapi import HTTPException
from passlib.context import CryptContext
from sqlalchemy import select
from app.config import get_settings
from app.database import SessionDep
from app.models import Role, User
from app.schemas.AuthShemas import UserloginShema, TokenShema



setting = get_settings()


pwd_content = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__rounds=12, 
)



def decode_token(token :str):
    return jwt.decode(
        token, 
        setting.SECRET_KEY , 
        algorithms=[setting.ALGORITHM] , 
    )



class AuthService():
   def  __init__(self , session : SessionDep):
       self.session = session

   @staticmethod
   def hash_password(password :str):
       return pwd_content.hash(password)
   
   @staticmethod
   def verify_password(planed_password : str, hash_password : str ): 
       return pwd_content.verify(planed_password , hash_password)
 
   def create_access_token(self , data:dict):
       to_encode = data.copy()
       exp  = datetime.now(timezone.utc) + timedelta(minutes=setting.ACCESS_TOKEN_EXPIRE_MINUTES)
       to_encode["exp"] = exp
       return jwt.encode(to_encode , setting.SECRET_KEY , algorithm= setting.ALGORITHM)
   

   async def register(self , user : UserloginShema):
       
       result = await self.session.execute(select(User).where(User.email == user.email))
       new_user = result.scalar_one_or_none()
       if new_user:
           raise HTTPException(status_code=400 , detail="Такой email уже зарегистрирован")
       
       new_user = User(name = user.name , email = user.email , password_hash = self.hash_password(user.password) , role = user.role)
       self.session.add(new_user)
       await self.session.commit()
       await self.session.refresh(new_user)
       return new_user
   
   async def login(self , email : str , password:str):
       result = await self.session.execute(select(User).where(User.email == email))
       user = result.scalar_one_or_none()
       if not user:
           raise HTTPException(status_code=401 , detail="Такой email не зарегистриован")
       if not self.verify_password(password, user.password_hash) :
           raise HTTPException(status_code=401 , detail="Не верный логин или пароль")
       token = self.create_access_token({"sub" : str(user.id )})
       return TokenShema(access_token=token)
   
   async def register_instruktor(self, user : UserloginShema , role: Role):
              
       result = await self.session.execute(select(User).where(User.email == user.email))
       new_user = result.scalar_one_or_none()
       if new_user:
           raise HTTPException(status_code=400 , detail="Такой email уже зарегистрирован")
       
       new_user = User(name = user.name , email = user.email , password_hash = self.hash_password(user.password) , role = Role.instructor)
       self.session.add(new_user)
       await self.session.commit()
       await self.session.refresh(new_user)
       return new_user
       

    


