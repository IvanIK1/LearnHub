
from fastapi import HTTPException
from sqlalchemy import desc, func, select 
from app.redis_client import redis_client
from app.database import SessionDep
import json
from app.models import Course, CourseCategory, Enrollment, Lesson, Level, Progress, Review

from app.schemas.CourseShema import CourseCreateShema, CourseResponsSchema, CourseUpdateSchema
from app.schemas.ReviewsSchema import ReviewResponce





class CurseService():
 def  __init__(self , session : SessionDep):
       self.session = session
 

 async def create(self , data : CourseCreateShema , user_id : int ):
     course = Course(**data.model_dump() , instructor_id = user_id)
     self.session.add(course)
     await self.session.commit()
     await self.session.refresh(course)

     keys = redis_client.keys("courses:list:*")
     if keys:
         redis_client.delete(*keys)
     return course

 

 async def delete(self , course_id ,  user_id : int):
     
     course = await self.session.get(Course , course_id)
     if not course:
         raise HTTPException(status_code= 404 , detail="Курс не найден")
     if course.instructor_id != user_id:
         raise HTTPException(status_code=403 , detail= "Вы не можете удалить")
   
     await self.session.delete(course)
     await self.session.commit()
     keys = redis_client.keys("courses:list:*")
     if keys:
         redis_client.delete(*keys)
     
     
 
 async def update(self , data : CourseUpdateSchema , course_id : int, user_id:int):
      course = await self.session.get(Course , course_id)
      if not course:
         raise HTTPException(status_code= 404 , detail="Курс не найден")
      if course.instructor_id != user_id:
         raise HTTPException(status_code=403 , detail= "Вы не можете обновить ")
      for field, value in data.model_dump(exclude_unset=True).items():
        setattr(course, field, value)

      await self.session.commit()
      await self.session.refresh(course)
      keys = redis_client.keys("courses:list:*")
      if keys:
         redis_client.delete(*keys)
      return course
      
 async def get_progress(self , user_id: int , course_id:int):
    course = await self.session.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=404 , detail="Курс не найден")
    count_lesson = await self.session.execute(select(
                                                     func.count(Lesson.course_id).label("count_lessons")
                                                     ).where(Lesson.course_id == course_id))
    
    lessons_comlete = await self.session.execute(select(func.count(Progress.is_completed)
                                                        ).join(Lesson, Progress.lesson_id == Lesson.id
                                                        ).where(Progress.is_completed == True
                                                        ).where(Progress.user_id == user_id
                                                        ).where(Lesson.course_id == course_id))
    count = count_lesson.scalar()
    lessons = lessons_comlete.scalar()
    if count ==0 :
        progress = 0 
    else:
        progress = round(lessons/count *100 , 1)
    return {
              "course_id": course_id,
              "total_lessons": count,
              "completed": lessons,
              "progress": progress,
    }
 

 async def get_curses_by_category(self , limit: int, offset: int,  category_id: int | None = None, level: Level | None = None ):
     sub1 = select(Course.id , func.avg(Review.rating).label("avg_rating")).outerjoin(Review, Review.course_id == Course.id).group_by(Course.id).subquery()
     sub2 = select(Course.id , func.count(Enrollment.id).label("count_enrlomnents")).outerjoin(Enrollment, Enrollment.course_id == Course.id).group_by(Course.id).subquery()
     courses = select(Course , sub1.c.avg_rating , sub2.c.count_enrlomnents 
                                                 ).outerjoin(sub1, Course.id == sub1.c.course_id).outerjoin(sub2 , Course.id == sub2.c.course_id)
     if category_id is not None:
       courses = courses.join(CourseCategory , CourseCategory.course_id == Course.id).where(CourseCategory.category_id == category_id)
     if level is not None:
       courses = courses.where(Course.level == level)
     
     courses = courses.offset(offset).limit(limit)

     res = await self.session.execute(courses)
     cours = res.all()
     return cours
 
 async def get_curses_by_category_cash(   self,
                                          limit: int,
                                          offset: int,
                                          category_id: int | None = None,
                                          level: Level | None = None ):
     
     cash_key = f"courses:list:{category_id}:{level}:{offset}:{limit}"
     cashed = await redis_client.get(cash_key)

     if cashed:
         return json.loads(cashed)
     
     courses = await self.get_curses_by_category(limit , offset , category_id , level)
     result = [CourseResponsSchema.model_validate(p).model_dump() for p in courses]
     await redis_client.setex(cash_key , 300 , json.dumps(result))
     return result
     
 
 async def get_most_populare(self , limit: int, offset: int):
    sub   = await self.session.execute(select((Course , func.count(Enrollment.id).label("count_enrlomnents")
                   ).outerjoin(Enrollment , Enrollment.course_id == Course.id
                   ).group_by(Course.id).order_by(desc("count_enrlomnents")
                                                  ).offset(offset).limit(limit)))
    res = sub.all()
    return res
 

 async def get_most_populare_cash(self , limit: int, offset: int):
     
     cash_key = f"courses:popular:{offset}:{limit}"
     cashed = await redis_client.get(cash_key)
     if cashed:
         return json.loads(cashed)
     
     populars = await self.get_most_populare(limit , offset)
     result = [CourseResponsSchema.model_validate(p).model_dump() for p in populars]
     await redis_client.setex(cash_key , 900 , json.dumps(result))
     return result
 
 async def get_reviews_by_courses_id(self , id:int):

        course = await self.session.get(Course , id)

        if not course:
            raise HTTPException(status_code=404 , detail="Такого курса не существует")
        

        reviews_ = await self.session.execute(select(Review , Course.id)
                                             .where(Course.id == id))
    
        return reviews_.scalars().all() 
 
 async def get_reviews_by_courses_id_cash(self , id:int):
     cash_key = f"courses:{id}:reviews"
     cashed = await redis_client.get(cash_key)
     if cashed:
         return json.loads(cashed)
     
     reviews = await self.get_reviews_by_courses_id( id) 
      
     result = [ReviewResponce.model_validate(p).model_dump() for p in reviews]
     await redis_client.setex(cash_key , 300 , json.dumps(result))
     return result
        

    

     
    

