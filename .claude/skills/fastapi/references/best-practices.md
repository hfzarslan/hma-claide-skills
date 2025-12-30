# FastAPI Best Practices

## Project Structure

### Recommended Layout

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   └── deps.py
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── users.py
│   │       └── items.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── item.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── item.py
│   └── crud/
│       ├── __init__.py
│       ├── user.py
│       └── item.py
├── tests/
├── requirements.txt
├── .env
└── README.md
```

## Configuration Management

**Use pydantic-settings:**
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str
    DATABASE_URL: str
    SECRET_KEY: str

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

## Request/Response Patterns

### Use Pydantic Models

```python
from pydantic import BaseModel, validator

class ItemBase(BaseModel):
    name: str
    price: float

    @validator('price')
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('must be positive')
        return v

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int

    class Config:
        from_attributes = True
```

### Response Models

```python
@app.post("/items", response_model=ItemResponse)
async def create_item(item: ItemCreate):
    # response_model ensures only ItemResponse fields are returned
    return created_item
```

## Dependency Injection

**Reusable dependencies:**
```python
from fastapi import Depends

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme)):
    # Validate token and return user
    return user

@app.get("/items")
async def read_items(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return items
```

## Error Handling

**Custom exception handlers:**
```python
from fastapi import HTTPException
from fastapi.responses import JSONResponse

class CustomException(Exception):
    def __init__(self, message: str):
        self.message = message

@app.exception_handler(CustomException)
async def custom_exception_handler(request, exc: CustomException):
    return JSONResponse(
        status_code=400,
        content={"message": exc.message}
    )
```

**Consistent error responses:**
```python
@app.get("/items/{item_id}")
async def get_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
```

## Background Tasks

```python
from fastapi import BackgroundTasks

def send_email(email: str, message: str):
    # Send email logic
    pass

@app.post("/send-notification")
async def send_notification(
    email: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(send_email, email, "Welcome!")
    return {"message": "Email will be sent"}
```

## Middleware

**CORS:**
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Custom middleware:**
```python
from starlette.middleware.base import BaseHTTPMiddleware

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        logger.info(f"Request: {request.method} {request.url}")
        response = await call_next(request)
        logger.info(f"Response: {response.status_code}")
        return response

app.add_middleware(LoggingMiddleware)
```

## Versioning

**URL path versioning:**
```python
from fastapi import APIRouter

api_v1 = APIRouter(prefix="/api/v1")
api_v2 = APIRouter(prefix="/api/v2")

api_v1.include_router(users.router, tags=["users"])
api_v2.include_router(users_v2.router, tags=["users"])

app.include_router(api_v1)
app.include_router(api_v2)
```

## Performance

**Use async properly:**
```python
# Good - truly async operation
@app.get("/data")
async def get_data():
    data = await fetch_from_external_api()
    return data

# Good - I/O bound with database
@app.get("/users")
async def get_users(db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(User))
    return result.scalars().all()

# Avoid - blocking operation in async
@app.get("/heavy")
async def heavy_computation():
    result = expensive_cpu_operation()  # Blocks event loop!
    return result
```

**Connection pooling:**
```python
engine = create_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=0,
    pool_pre_ping=True
)
```

## Security Checklist

- [ ] Use HTTPS in production
- [ ] Set proper CORS origins
- [ ] Hash passwords (never store plain text)
- [ ] Validate all input with Pydantic
- [ ] Use environment variables for secrets
- [ ] Implement rate limiting
- [ ] Add request size limits
- [ ] Enable CSRF protection for forms
- [ ] Use security headers
- [ ] Keep dependencies updated

## Documentation

**Customize OpenAPI:**
```python
app = FastAPI(
    title="My API",
    description="API description",
    version="1.0.0",
    openapi_tags=[
        {"name": "users", "description": "User operations"},
        {"name": "items", "description": "Item operations"}
    ]
)

@app.get("/items", tags=["items"])
async def read_items():
    """
    Get all items.

    This endpoint returns a list of all items in the database.
    """
    return items
```
