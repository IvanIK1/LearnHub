from pydantic import BaseModel



class CourseCreateShema(BaseModel):

    title: str 
    description: str
    level: str
    price: float
    is_published: bool

class CourseUpdateSchema(BaseModel):
    title: str | None = None
    description: str | None= None
    level: str| None= None
    price: float| None= None
    is_published: bool| None= None



class CourseResponsSchema(BaseModel):
    id : int    
    description: str
    level: str
    price: float
    is_published: bool



    


    


