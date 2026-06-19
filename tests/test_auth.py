import pytest



@pytest.mark.asyncio
async def test_tegister(client):
    responce = await client.post("/auth/register" , json= {
        "email": "ivan@test.com",
        "name": "Иван",
        "password": "pass123",
    })
    assert responce.status_code == 201
    data = responce.json()
    assert data["email"] == "ivan@test.com"
    assert data["name"] == "Иван"
    assert "password" not in data
    assert "password_hash" not in data


@pytest.mark.asyncio
async def test_login(client):
    responce = await client.post("/auth/login" , data = {
        "email": "ivan@test.com",
        "name": "Иван",
        "password": "pass123",
    })
    assert responce.status_code == 200
    data = responce.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer" 