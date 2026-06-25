import pytest




@pytest.mark.django_db
def test_register_with_weak_password_faild(api_client):
    response = api_client.post("/api/register/", {
        "username": "newuser",
        "password": "123456",
    })
    assert response.status_code == 400

@pytest.mark.django_db
def test_register_with_strong_password_succeeds(api_client):
    response = api_client.post("/api/register/", {
        "username": "newuser",
        "password": "StrongPass123",
    })
    assert response.status_code == 201