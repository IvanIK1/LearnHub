from pydantic import BaseModel
from pydantic import ConfigDict



class LessonCreateShema(BaseModel):

    title: str 
    course_id :int
    content: str
    video_url  : str

class LessonUpdateSchema(BaseModel):
    title: str | None = None
    content: str | None= None
    video_url: str| None= None
    order_num: int | None = None        
    duration_min: int | None = None 



class LessonResponseSchema(BaseModel):
    id: int
    course_id: int
    title: str
    content: str | None = None
    video_url: str | None = None
    order_num: int
    duration_min: int | None = None
    model_config = ConfigDict(from_attributes=True)



    


    


