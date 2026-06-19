from fastapi import APIRouter
from fastapi.params import Depends
from app.database import SessionDep
from app.dependencies import get_current_user
from app.models import User
from app.schemas.ReviewsSchema import ReviewsCreateShema , ReviewResponce
from service.reviews import ReviesService


router = APIRouter(prefix="/reviews" , tags=["review"])


@router.post("/" , status_code= 200 , response_model=ReviewResponce)
async def create(session : SessionDep  , data : ReviewsCreateShema , user:User = Depends(get_current_user)):
    service = ReviesService(session)
    return await service.create(data , user_id= user.id)

@router.delete("/{id}" , status_code=204)
async def delete(session:SessionDep , id:int , user:User = Depends(get_current_user)):
    service = ReviesService(session)
    return await service.delete(user.id , id)