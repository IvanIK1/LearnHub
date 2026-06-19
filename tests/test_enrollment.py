import pytest



@pytest.mark.asyncio
async def test_enroll(client , student_headers ,created_course ):
    responce =await client.post(f"/course/{created_course['id']}/enroll" , json = {
        "course_id" : created_course['id']
    } , headers= student_headers)

    assert responce.status_code == 200


@pytest.mark.asyncio
async def test_enroll_double(client , student_headers , created_course_is , enrolled_student):
    responce = await client.post(f"/course/{created_course_is['id']}/enroll" , json= {
        "course_id" : created_course_is['id']
    }, headers=student_headers)

    assert responce.status_code == 400


@pytest.mark.asyncio
async def test_enroll_is_not_public(client, student_headers , created_course_is):
    responce = await client.post(f"/course/{created_course_is['id']}/enroll" , json = {
        "course_id" : created_course_is['id']
    } , headers=student_headers)

    assert responce.status_code == 400

