
import json

from sqlalchemy import  distinct, func, select 
from app.redis_client import redis_client
from app.database import SessionDep

from app.models import Course,  Enrollment, Review
from app.schemas.InstructorsShemas import StatsResponce





class InstructorsService():
    def __init__(self , session : SessionDep):
        self.session = session
    
    async def get_stats(self , id : int):
 
        
        courses = await self.session.execute(select(
                                func.count(distinct(Course.id)).label("total_courses"),
                                func.count(distinct(Enrollment.id)).label("total_students"), 
                                func.avg(Review.rating).label("avg_rating"),
                               ).select_from(Course
                                           ).outerjoin(Enrollment , Enrollment.course_id == Course.id
                                           ).outerjoin(
                                               Review, Review.course_id == Course.id
                                           ).where(Course.instructor_id == id))
        encome = await  self.session.execute(select(func.sum(Course.price).label("total_encome")
                                                          ).select_from(Enrollment
                                                                        ).join(Course , Enrollment.course_id == Course.id
                                                                               ).where(Course.instructor_id == id))
        total_encome = encome.scalar() or 0 
        total_courses = courses.first()

        return {"total_courses" : total_courses.total_courses , 
                "total_students" : total_courses.total_students , 
                "avg_rating" :total_courses.avg_rating , 
                 "total_income" : total_encome}
        

    async def get_stats_cash(self , id : int):
        cash_key = f"instructors:{id}:stats"

        cashed = await redis_client.get(cash_key)
        if cashed:
            return json.loads(cashed)
        
        encome = await self.get_stats(id)

       

        await redis_client.setex(cash_key , 600 ,  json.dumps( encome))

        return  encome


        



        

