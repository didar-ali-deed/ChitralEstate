import pytest
from app import create_app, db
from app.models import User, Property

@pytest.fixture()
def app():
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret",
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
        "WTF_CSRF_ENABLED": False,
    })
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture()
def client(app):
    return app.test_client()

def register(client, username="tester", email="tester@example.com"):
    return client.post("/signup", data={
        "username": username, "email": email, "password": "correct-horse-battery"
    }, follow_redirects=True)

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_signup_and_login(client):
    response = register(client)
    assert response.status_code == 200
    assert b"Your account has been created" in response.data
    client.post("/logout")
    response = client.post("/login", data={
        "email": "tester@example.com", "password": "correct-horse-battery"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"tester" in response.data

def test_duplicate_email_is_rejected(client):
    register(client)
    response = client.post("/signup", data={
        "username": "another", "email": "tester@example.com", "password": "long-password"
    }, follow_redirects=True)
    assert b"already registered" in response.data

def test_authenticated_user_can_publish_and_find_listing(client):
    register(client)
    response = client.post("/property/new", data={
        "title": "Sunny Chitral House", "description": "A family home near the bazaar.",
        "price": "12500000", "address": "Main Road", "city": "Chitral",
        "property_type": "House", "bedrooms": "3", "bathrooms": "2", "area_sqft": "1800"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Sunny Chitral House" in response.data
    response = client.get("/?q=Sunny")
    assert b"Sunny Chitral House" in response.data

def test_listing_creation_requires_login(client):
    response = client.get("/property/new")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]
