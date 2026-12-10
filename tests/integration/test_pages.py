import pytest


@pytest.mark.parametrize(
    "endpoint, expected_text",
    [
        ("/", "Welcome to the Calculator"),
        ("/register", "Create an Account"),
        ("/login", "Login"),
        ("/dashboard", "Calculation History")
    ]
)
def test_application_pages(client, endpoint, expected_text):
    response = client.get(endpoint)

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert expected_text in response.text


def test_dashboard_cache_control(client):
    response = client.get("/dashboard")

    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"


@pytest.mark.parametrize(
    "endpoint",
    [
        "/static/css/style.css",
        "/static/js/register.js",
        "/static/js/login.js",
        "/static/js/dashboard.js",
        "/static/js/calculations.js",
        "/static/js/history.js",
        "/static/js/profile.js",
        "/static/js/reports.js"
    ]
)
def test_static_files(client, endpoint):
    response = client.get(endpoint)

    assert response.status_code == 200
    assert len(response.content) > 0


def test_missing_static_file(client):
    response = client.get("/static/js/missing.js")

    assert response.status_code == 404
