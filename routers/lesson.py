from fastapi import APIRouter
from fastapi.params import Depends
from app.database import SessionDep
from app.dependencies import  get_current_user, is_instructor
from app.models import User
from app.schemas.LessonsSchema import LessonCreateShema, LessonResponseSchema, LessonUpdateSchema
from service.lessons import LessonService 




router = APIRouter(prefix= "/lessons" , tags= ["lessons"])


@router.post("/" , response_model= LessonResponseSchema , status_code= 200)
async def create(session:SessionDep , data:LessonCreateShema , course_id : int ,   user : User = Depends(is_instructor)):
    service = LessonService(session)
    return await service.create(data , course_id , user.id)

@router.delete("/{lesson_id}" , status_code=204)
async def delete(session:SessionDep , lesson_id : int ,  user : User = Depends(is_instructor)):
    service = LessonService(session)
    return await service.delete(lesson_id , user.id )


@router.patch("/{lesson_id}" , status_code=200 , response_model=LessonResponseSchema , )
async def update(session : SessionDep , data:  LessonUpdateSchema , lesson_id:int , user : User = Depends(is_instructor)):
    service = LessonService(session)
    return await service.update(data , lesson_id , user.id  )



@router.post("/{lesson_id}/comlete" , response_model= LessonResponseSchema , status_code= 200)
async def create(session:SessionDep ,  lesson_id : int ,   user : User = Depends(get_current_user)):
    service = LessonService(session)
    return await service.lesson_complete(user.id , lesson_id)




