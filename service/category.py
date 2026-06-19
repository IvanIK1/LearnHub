from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from app.database import SessionDep
from app.models import Category
from app.schemas.CategorySchema import CategoryCreateSchema


class CategoryService:
    def __init__(self, session: SessionDep):
        self.session = session

    async def create(self, data: CategoryCreateSchema) -> Category:
        category = Category(name=data.name)
        self.session.add(category)
        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            raise HTTPException(status_code=409, detail="Категория уже существует")
        await self.session.refresh(category)
        return category
