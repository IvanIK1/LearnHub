from fastapi import APIRouter, Depends

from app.database import SessionDep
from app.dependencies import is_admin
from app.models import User
from app.schemas.CategorySchema import CategoryCreateSchema, CategoryResponse
from service.category import CategoryService


router = APIRouter(prefix="/categories", tags=["categories"])


@router.post("/", response_model=CategoryResponse, status_code=201)
async def create_category(
    session: SessionDep,
    data: CategoryCreateSchema,
    user: User = Depends(is_admin),
):
    service = CategoryService(session)
    return await service.create(data)
