from fastapi import HTTPException
from sqlalchemy import select
from app.database import SessionDep
from app.models import Enrollment, EnrollmentStatus, Review

from app.schemas.ReviewsSchema import ReviewsCreateShema



class ReviesService():
    def __init__(self, session:SessionDep):
        self.session = session

    async def create(self , data :  ReviewsCreateShema , user_id : int ):

        review = await self.session.execute(select(Review)
                                            .where(Review.user_id == user_id)
                                            .where(Review.course_id == data.course_id))
        existing_review = review.scalar_one_or_none()
        if existing_review : 
            raise HTTPException(status_code= 400 , detail="Вы уже оставили отзыв на данный курс")
        
        enrollment_ = await self.session.execute(select(Enrollment)
                                                .where(Enrollment.user_id == user_id)
                                                .where(Enrollment.course_id == data.course_id)
                                                .where(Enrollment.status == EnrollmentStatus.completed))
        enrollment = enrollment_.scalar_one_or_none()
        if not enrollment:
            raise HTTPException(status_code=403 , detail="Вы не можете оставить отзыв")
        
        new_review = Review(**data.model_dump() , user_id = user_id)
        self.session.add(new_review)
        await self.session.commit()
        await self.session.refresh(new_review)
        return new_review

        
    async def update(self):
        pass
    async def delete(self , user_id : int , id : int):

        res = await self.session.get(Review , id)
        if not res:
            raise HTTPException(status_code=404 , detail="There is no such review")
        if res.user_id != user_id:
            raise HTTPException(status_code=403 , detail="You cant delete review")
        await self.session.delete(res)
        await self.session.commit()
        


        
        
