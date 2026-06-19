from fastapi import HTTPException
from sqlalchemy import select
from app.database import SessionDep
from app.models import Course, Lesson, Progress
from app.schemas.LessonsSchema import LessonCreateShema, LessonUpdateSchema





class LessonService():
 def  __init__(self , session : SessionDep):
       self.session = session
 

 async def create(self , data : LessonCreateShema ,  user_id: int ):
     course = await self.session.get(Course, data.course_id )
     if not course:
        raise HTTPException(status_code=404 , detail="Нельзя добавить урок. Курс не найден")
     if course.instructor_id != user_id:
         raise  HTTPException(status_code=403 , detail="Это не ваш курс")
     new_lesson = Lesson(
         course_id = data.course_id, 
         title = data.title,
         content = data.content , 
         video_url = data.video_url

     )
     self.session.add(new_lesson)
     await self.session.commit()
     await self.session.refresh(new_lesson)
     return new_lesson
     
 

 

 async def delete(self ,    lesson_id : int ,  user_id: int ):
     
     lesson = await self.session.get(Lesson, lesson_id )
     course = await self.session.get(Course, lesson.course_id )
     if not course:
         raise HTTPException(status_code= 404 , detail="Курс не найден")
     if course.instructor_id != user_id:
         raise  HTTPException(status_code=403 , detail="Это не ваш курс")
     if not lesson :
         raise HTTPException(status_code= 404 , detail="Урок не найден")
     
    
     await self.session.delete(lesson)
     await self.session.commit()
     
 
 async def update(self , data : LessonUpdateSchema , lesson_id : int, user_id: int ):
     
      lesson = await self.session.get(Lesson, lesson_id )
      course = await self.session.get(Course, lesson.course_id)
      if not course:
         raise HTTPException(status_code= 404 , detail="Курс не найден")
      if course.instructor_id != user_id:
         raise  HTTPException(status_code=403 , detail="Это не ваш курс")
      if not lesson :
         raise HTTPException(status_code= 404 , detail="Урок не найден")
      
      for field, value in data.model_dump(exclude_unset=True).items():
        setattr(lesson, field, value)
      await self.session.commit()
      await self.session.refresh(lesson)
      return lesson
      
 async def lesson_complete(self, user_id , lesson_id):
        stmt = await self.session.execute(select(Progress).where(Progress.user_id == user_id
                                                     ).where(Progress.lesson_id == lesson_id))
        ext = stmt.scalar_one_or_none()
        if  ext:
            raise HTTPException(400 , detail="Уже прошли")

        new_progress = Progress(
                user_id = user_id , 
                lesson_id = lesson_id , 
                is_completed = True
            )
        self.session.add(new_progress)
        await self.session.commit()
        await self.session.refresh(new_progress)
        return new_progress
