# Testing FastAPI Applications

## Setup

**Install:**
```bash
pip install pytest httpx
```

**Test structure:**
```
tests/
├── __init__.py
├── conftest.py
├── test_api.py
└── test_auth.py
```

## Basic Testing

**Using TestClient:**
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_item():
    response = client.post(
        "/items",
        json={"name": "Test", "price": 10.0}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test"
    assert "id" in data
```

## Database Testing

**Test database fixture (conftest.py):**
```python
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from main import app

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
```

**Using fixtures:**
```python
def test_create_user(client):
    response = client.post(
        "/users",
        json={"email": "test@test.com", "username": "test", "password": "test123"}
    )
    assert response.status_code == 201
    assert response.json()["email"] == "test@test.com"
```

## Authentication Testing

```python
def get_auth_header(client):
    response = client.post(
        "/auth/login",
        data={"username": "testuser", "password": "testpass"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_protected_route(client):
    # Create user
    client.post("/auth/register", json={"username": "testuser", "password": "testpass", "email": "test@test.com"})

    # Get token
    headers = get_auth_header(client)

    # Access protected route
    response = client.get("/users/me", headers=headers)
    assert response.status_code == 200
```

## Async Testing

**For async endpoints:**
```python
import pytest
from httpx import AsyncClient
from main import app

@pytest.mark.anyio
async def test_async_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
```

## Mocking Dependencies

```python
from unittest.mock import Mock

def test_with_mock(client):
    mock_service = Mock()
    mock_service.get_data.return_value = {"data": "mocked"}

    app.dependency_overrides[get_service] = lambda: mock_service

    response = client.get("/data")
    assert response.json() == {"data": "mocked"}

    app.dependency_overrides.clear()
```

## Coverage

**Install:**
```bash
pip install pytest-cov
```

**Run with coverage:**
```bash
pytest --cov=app tests/
```

**Generate HTML report:**
```bash
pytest --cov=app --cov-report=html tests/
```
