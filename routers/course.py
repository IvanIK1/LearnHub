from fastapi import APIRouter
from fastapi.params import Depends

from app.database import SessionDep
from app.dependencies import get_current_user, is_instructor
from app.models import Level, User
from app.schemas.CourseShema import CourseCreateShema, CourseResponsSchema, CourseUpdateSchema
from app.schemas.EnrollmentShema import EnrollmentCreateShema
from app.schemas.ReviewsSchema import ReviewResponce
from service.course import CurseService
from service.enrollment import EnrollmentService




router = APIRouter(prefix="/course" , tags=["course"])



@router.post("/" , response_model=CourseResponsSchema ,  status_code=201 )
async def create(session : SessionDep , data : CourseCreateShema , user : User = Depends(is_instructor)):
    service = CurseService(session)
    return await service.create(data , user.id)

@router.patch("/{course_id}" , response_model= CourseCreateShema , status_code=200)
async def update(session : SessionDep , data:CourseUpdateSchema , course_id:int , user : User = Depends(is_instructor)):
    service =CurseService(session)
    return  await service.update(data ,  course_id , user.id)

@router.delete("/{course_id}" , status_code=204)
async def delete(session : SessionDep , course_id:int , user: User = Depends(is_instructor)):
    service = CurseService(session)
    return await service.delete(course_id , user.id)

@router.post("/{id}/enroll" , status_code=200)
async def create_enroll(session : SessionDep , data:EnrollmentCreateShema , user: User = Depends(get_current_user)):
    service = EnrollmentService(session)
    return await service.create_enrollment(data , user.id)

@router.get("/{id}/progress" , status_code=200 )
async def get_progress(session : SessionDep , id : int , user:User = Depends(get_current_user)):
    service = CurseService(session)
    return await service.get_progress(user.id , id)



@router.get("/popular" , status_code= 200, response_model=list[CourseResponsSchema])
async def get_populare(session : SessionDep , limit: int = 10 , offset:int = 0):
    service = CurseService(session)
    return await service.get_most_populare_cash(limit , offset)


@router.get("/{category_id}" , status_code=200 , response_model=list[CourseResponsSchema])
async def get_curses_by_category(session:SessionDep , category_id : int ,
                                 level: Level,
                                 limit: int = 10,
                                 offset:int = 0 ):
    service = CurseService(session)
    return await service.get_curses_by_category_cash(limit , offset , category_id , level)

@router.get("/{id}/reviews" , status_code=200 , response_model=list[ReviewResponce])
async def get_reviews(session:SessionDep , id:int):
    service = CurseService(session)
    return await service.get_reviews_by_courses_id_cash(id)


