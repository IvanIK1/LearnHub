from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from routers import auth, course, lesson, reviews, instructors, category

settings = get_settings()

app = FastAPI(title="LearnHub")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(course.router)
app.include_router(lesson.router)
app.include_router(reviews.router)
app.include_router(instructors.router)
app.include_router(category.router)
