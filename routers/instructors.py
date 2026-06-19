from fastapi import APIRouter
from fastapi.params import Depends
from app.database import SessionDep
from app.dependencies import is_instructor
from app.models import  User
from app.schemas.InstructorsShemas import StatsResponce
from service.instructors import InstructorsService



router = APIRouter(prefix="/instructors" , tags=["instructors"])


@router.get("/{id}/stats" , response_model=StatsResponce)
async def get_stats_by_id(session : SessionDep , user:User = Depends(is_instructor)):
    service = InstructorsService(session)
    return await service.get_stats_cash(user.id )