from pydantic import BaseModel


class StatsResponce(BaseModel):
    total_courses : int 
    total_students : int
    avg_rating : int 
    total_income : int

