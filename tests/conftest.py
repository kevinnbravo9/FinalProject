import os

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.engine import make_url

from app.database import Base, get_db, get_engine, get_sessionmaker
from app.main import app
from app import models

load_dotenv(".env")


@pytest.fixture(scope="session")
def test_engine():
    database_url = os.environ["TEST_DATABASE_URL"]

    if make_url(database_url).database != "final_project_test_db":
        raise RuntimeError("Tests must use the test database.")

    engine = get_engine(database_url)

    with engine.connect() as connection:
        database = connection.execute(
            text("SELECT current_database()")
        ).scalar()

        if database != "final_project_test_db":
            raise RuntimeError("Incorrect test database.")

    yield engine

    engine.dispose()


@pytest.fixture
def db_session(test_engine):
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    TestingSessionLocal = get_sessionmaker(test_engine)
    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)


@pytest.fixture
def registered_user(client):
    user = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "TestPassword123"
    }

    response = client.post("/register", json=user)

    assert response.status_code == 201

    return user


@pytest.fixture
def auth_headers(client, registered_user):
    response = client.post(
        "/login",
        data={
            "username": registered_user["username"],
            "password": registered_user["password"]
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}
