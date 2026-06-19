from pydantic import Field
from pydantic import BaseModel

class ReviewsCreateShema(BaseModel):

    course_id : int 
    rating:int   = Field(ge=1, le=5)
    comment : str | None = None


class ReviewResponce(ReviewsCreateShema):
    id : int
    user_id : int
    
    