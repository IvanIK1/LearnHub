import pytest






@pytest.mark.asyncio
async def test_comletr(client , student_headers , created_lesson , enrolled_student):
    responce = await client.post(f"/lessons/{created_lesson['id']}/complete" , headers= student_headers)
    assert responce.status_code == 200
    data = responce.json()
    assert data["is_completed"] == True
    assert "user_id" not in data
@pytest.mark.asyncio
async def test_comlete_one_more_times(client , student_headers , created_lesson , enrolled_student):
    responce = await client.post(f"/lessons/{created_lesson['id']}/complete" , headers= student_headers)
    assert responce.status_code == 200
    data = responce.json()
    assert data["is_completed"] == True
    assert "user_id" not in data

    responce2 = await client.post(f"/lessons/{created_lesson['id']}/complete" , headers= student_headers)

    assert responce2.status_code == 400


@pytest.mark.asyncio
async def test_get_progress(client , student_headers , created_course , enrolled_student):
    responce = await client.get(f"/course/{created_course['id']}/progress" , headers = student_headers )

    assert responce.status_code == 200
    data = responce.json()
    assert "progress" in data
    assert isinstance(data["progress"] , float)

