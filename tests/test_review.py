import pytest


@pytest.mark.asyncio
async def test_create_review_test(client , created_course , student_headers):
    responce = await client.post("/reviews/" , json = {
        "course_id" : created_course['id'] , 
        "rating" : 5 ,
        "comment" : "This is course was greate"
    } , headers = student_headers )

    assert responce.status_code == 200

@pytest.mark.asyncio
async def test_create_review_test_without_enroll(client , created_course , student_headers  , ):
 responce = await client.post("/reviews/" , json = {
        "course_id" : created_course['id'] , 
        "rating" : 5 ,
        "comment" : "This is course was greate"
    } , headers = student_headers )

 assert responce.status_code == 403

@pytest.mark.asyncio
async def test_create_review_dubl(client , created_course , student_headers):
    responce = await client.post("/reviews/" , json = {
        "course_id" : created_course['id'] , 
        "rating" : 5 ,
        "comment" : "This is course was greate"
    } , headers = student_headers )

   
    responce2 = await client.post("/reviews/" , json = {
        "course_id" : created_course['id'] , 
        "rating" : 5 ,
        "comment" : "This is course was greate"
    } , headers = student_headers )
    assert responce2.status_code == 400


@pytest.mark.asyncio
async def test_get_review_test(client , created_course ):
   responce = await client.get(f"/course/{created_course['id']}/reviews")
   assert responce.status_code == 200
   data =responce.json()
   assert isinstance(data , list)

@pytest.mark.asyncio
async def test_delete_my_review(client  , created_review , student_headers):
   responce = await client.delete(f"/reviews/{created_review['id']}/" , headers = student_headers)
   assert responce.status_code == 204


@pytest.mark.asyncio
async def test_delete_notmy_review(client ,   instructor_headers , created_review ):
   responce = await client.delete(f"/reviews/{created_review['id']}/" , headers = instructor_headers)
   assert responce.status_code == 403
   
