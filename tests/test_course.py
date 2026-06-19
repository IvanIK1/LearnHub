import pytest



@pytest.mark.asyncio
async def test_create_by_instructor (client ,instructor_headers ):

    responce = await client.post("/course/" , json={
        "title": "Test Course",
        "description": "Test description",
        "level": "beginner",
        "price": 10.00,
        "is_published": True
    } , headers= instructor_headers)

    assert responce.status_code == 201

@pytest.mark.asyncio
async def test_create_by_student(client, student_headers):
    responce = await client.post("/course/" , json={
         "title": "Test Course",
        "description": "Test description",
        "level": "beginner",
        "price": 10.00,
        "is_published": True
    } , headers= student_headers)

    assert responce.status_code == 403
    assert responce.json()["detail"] == "You are not instructor"



@pytest.mark.asyncio
async def test_create_without_token(client):
    responce = await client.post("/course/" , json={

         "title": "Test Course",
        "description": "Test description",
        "level": "beginner",
        "price": 10.00,
        "is_published": True
    })

    assert responce.status_code == 401




@pytest.mark.asyncio
async def test_update(client, instructor_headers , created_course ):
    responce = await client.patch(f"/course/{created_course['id']}/" , json = {
        "title" : "title2" , 
    } , headers= instructor_headers)

    assert  responce.status_code == 200



@pytest.mark.asyncio
async def test_update_other_user(client, instructor_headers , created_course):
     responce = await client.patch(f"/course/{created_course['id']}/" , json = {
        "title" : "title2" , 
        "course_id" : created_course['id'] , 
        "user_id" : str ( int(instructor_headers['sub']) +1 )
    } , headers= instructor_headers)
     
     assert responce.status_code == 403

@pytest.mark.asyncio
async def test_delete(client, instructor_headers , created_course):
    responce = await client.delete(f"/course/{created_course['id']}/" , json = {
         "course_id" : created_course['id'] , 
         "user_id" : instructor_headers['sub']
           } ,  headers= instructor_headers)

    assert responce.status_code == 204

@pytest.mark.asyncio
async def test_catalog(client,  created_course):
    responce = await client.get(f"/course/{created_course['id']}/" , params={
    "category_id": 1,
    "level": "beginner",
} )

    assert responce.status_code == 200
    data = responce.json()
    assert isinstance(data , list)

@pytest.mark.asyncio
async def test_popular(client,  created_course):
     responce = await client.get( "/course/popular" , params={"limit": 10 , "offset": 0} )
      
     assert responce.status_code == 200

     data = responce.json()
     assert len(data) > 0   
     assert isinstance(data , list)
     assert "title" in data[0]



