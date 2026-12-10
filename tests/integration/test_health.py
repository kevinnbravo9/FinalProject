from sqlalchemy import text


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_database_connection(db_session):
    database = db_session.execute(
        text("SELECT current_database()")
    ).scalar()

    assert database == "final_project_test_db"


def test_authenticated_profile(client, auth_headers):
    response = client.get(
        "/users/me",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["username"] == "testuser"
    assert response.json()["email"] == "test@example.com"
    assert "hashed_password" not in response.json()
