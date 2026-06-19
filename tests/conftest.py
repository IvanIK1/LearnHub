
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.main import app
from app.database import get_session
from app.models import Base


TEST_DATABASE_URL = "postgresql+asyncpg://postgres:1212@localhost:5432/learnhub_test"

test_engine = create_async_engine(TEST_DATABASE_URL)
test_sessionmaker = async_sessionmaker(test_engine , class_=AsyncSession , expire_on_commit=False)


@pytest.fixture(scope="session" , autouse=True)
async def setup_database():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def session():
    async with test_sessionmaker() as session:
        yield session
        await session.rollback()


@pytest.fixture
async def client(session):
    async def override_session():
        yield session
    app.dependency_overrides[get_session] = override_session
    transport = ASGITransport(app= app)
    async with AsyncClient(transport=transport , base_url="http://test") as client:
        yield client
    app.dependency_overrides.clear()


@pytest.fixture
async def register_user(client):
    responce = await client.post("/auth/register" , json={
         "email": "ivan@test.com",
          "name": "Иван",
          "password": "pass1234",
    })
    return responce.json()

@pytest.fixture
async def auth_headers(client):
    await client.post("/auth/register" , json={
         "email": "ivan@test.com",
          "name": "Иван",
          "password": "pass1234",
    })
    responce = await client.post("/auth/login"  , data={
        "username": "ivan@test.com" , 
        "password": "pass1234"
    })
    token = responce.json()["access_token"]
    return  {"Authorization": f"Bearer {token}"}

@pytest.fixture
async def instructor_headers(client):
    await client.post("/auth/register" ,json={
         "email": "instructor@test.com",
          "name": "Иван",
          "password": "pass1234",
          "role" : "instructor"
    }) 

    responce = await client.post("/auth/login" ,data={
        "username": "instructor@test.com" , 
        "password": "pass1234"
    })
    token = responce.json()["access_token"]
    return  {"Authorization": f"Bearer {token}"}

@pytest.fixture
async def student_headers(client):
    await client.post("/auth/register" ,json={
         "email": "student@test.com",
          "name": "Иван",
          "password": "pass1234",
          "role" : "student"
    }) 

    responce = await client.post("/auth/login" ,data={
        "username": "student@test.com" , 
        "password": "pass1234"
    })
    token = responce.json()["access_token"]
    return  {"Authorization": f"Bearer {token}"}


@pytest.fixture()
async def created_course(client , instructor_headers):
    response = await client.post("/course/" , json={
        "title": "title1" , 
        "description":"description1" , 
        "level" : "beginner" , 
        "price": 12.00 , 
        "is_published" : True
    } , headers=instructor_headers) 
    course = response.json()
    return course

@pytest.fixture()
async def enrolled_student(client , student_headers , created_course):
    response = await client.post(f"courses/{created_course['id']}/enroll", 
     headers= student_headers)

    enrollment = response.json()
    return enrollment



@pytest.fixture
async def admin_headers(client):
    await client.post("/auth/register", json={
        "email": "admin@test.com",
        "name": "Админ",
        "password": "pass1234",
        "role": "admin",
    })
    response = await client.post("/auth/login", data={
        "username": "admin@test.com",
        "password": "pass1234",
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
async def created_category(client, admin_headers):
    response = await client.post("/categories/", json={
        "name": "Программирование",
    }, headers=admin_headers)
    category = response.json()
    return category

@pytest.fixture()
async def created_course_is(client , instructor_headers):
    response = await client.post("/course/" , json={
        "title": "title2" , 
        "description":"description1" , 
        "level" : "beginner" , 
        "price": 12.00 , 
        "is_published" : False
    } , headers=instructor_headers) 
    course = response.json()
    return course


@pytest.fixture()
async def created_lesson(client, instructor_headers, created_course):
    response = await client.post(
        "/lessons/",
     
        json={
            "title": "Test Lesson",
            "course_id": created_course["id"],
            "content": "Test content",
            "video_url": "https://example.com/video",
        },
        headers=instructor_headers,
    )
    lesson = response.json()
    return lesson


@pytest.fixture()
async def created_review(client , student_headers , created_course,enrolled_student):
    responce = await client.post("/reviews/" , json = {
        "course_id" : created_course['id'] , 
        "rating" : 5 ,
        "comment" : "This is course was greate"
    } , headers=student_headers)
    review = responce.json()
    return review