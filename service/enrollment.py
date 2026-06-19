from fastapi import HTTPException
from sqlalchemy import select
from app.database import SessionDep
from app.models import Course, Enrollment
from app.schemas.EnrollmentShema import EnrollmentCreateShema


class EnrollmentService():
    def __init__(self,session :SessionDep):
        self.session = session
    

    async def create_enrollment(self , data :  EnrollmentCreateShema, user_id : int):
        course = await self.session.get(Course , data.course_id )
        if not course : 
            raise HTTPException(status_code= 404 , detail="Курс не найден")
        if not course.is_published:
            raise HTTPException(status_code=400 , detail="Курс не опубликован")
        existing = await self.session.execute(select(Enrollment
                                                     ).where(Enrollment.user_id ==  user_id
                                                             ).where(Enrollment.course_id == data.course_id))
        if existing.scalar_one_or_none():
            raise HTTPException(status_code=400 , detail="Вы уже записанны на этот курс")
        new_enrollment = Enrollment(
            user_id =  user_id , 
            course_id = data.course_id,
         
        )
        self.session.add(new_enrollment)
        await self.session.commit()
        await self.session.refresh(new_enrollment)
        return new_enrollment
    

     
      
            


