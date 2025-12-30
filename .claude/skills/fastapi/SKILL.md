---
name: fastapi
description: FastAPI web framework skill for building REST APIs and web applications. Use when building FastAPI projects, creating APIs, adding features like database integration or authentication, structuring FastAPI applications, or when users ask to build/modify FastAPI code. Triggers include requests to create APIs, add endpoints, implement CRUD operations, set up authentication, integrate databases, add testing, or deploy FastAPI applications.
---

# FastAPI

Build REST APIs and web applications with FastAPI, from basic projects to production-ready applications.

## Quick Start

Choose a project template based on your needs:

**1. Basic Template** (`assets/basic/`)
- Simple REST API with in-memory storage
- Learn FastAPI fundamentals
- Use for: Hello world, learning, prototypes

**2. Database Template** (`assets/with-database/`)
- Structured app with SQLAlchemy
- CRUD operations with database
- Use for: APIs with persistent data

**3. Production Template** (`assets/production/`)
- Complete production setup
- JWT authentication, testing, Docker
- Use for: Real-world applications

### Creating a New Project

Use the project scaffolding script:

```bash
python scripts/create_project.py
```

Or manually copy a template:

```bash
cp -r assets/basic/ my-project/
cd my-project/
pip install -r requirements.txt
fastapi dev main.py
```

## Adding Features

### Database Integration

See `references/database.md` for:
- SQLAlchemy setup and configuration
- Model definitions with relationships
- CRUD operation patterns
- Alembic migrations
- Async database support

**Common pattern:**
```python
# 1. Define model (app/models/item.py)
# 2. Create schema (app/schemas/item.py)
# 3. Implement CRUD (app/crud/item.py)
# 4. Add API routes (app/api/items.py)
```

Generate CRUD boilerplate:
```bash
python scripts/generate_crud.py
```

### Authentication

See `references/authentication.md` for:
- JWT token authentication
- OAuth2 password flow
- Social auth (Google, GitHub)
- API key authentication
- Role-based access control

### Testing

See `references/testing.md` for:
- TestClient usage
- Database test fixtures
- Authentication testing
- Async testing
- Coverage reports

### Deployment

See `references/deployment.md` for:
- Docker and docker-compose
- Cloud platforms (AWS, GCP, Heroku)
- VPS deployment with Nginx
- SSL with Let's Encrypt
- Production best practices

## Project Structure

See `references/best-practices.md` for:
- Recommended directory layout
- Configuration management
- Dependency injection patterns
- Error handling
- Background tasks
- Middleware setup
- API versioning
- Performance optimization
- Security checklist

**Recommended structure:**
```
project/
├── app/
│   ├── api/v1/          # API routes
│   ├── core/            # Config, database, security
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   └── crud/            # Database operations
├── tests/               # Test files
├── main.py              # App entry point
└── requirements.txt
```

## Common Tasks

**Add a new endpoint:**
1. Define Pydantic schema in `app/schemas/`
2. Create database model in `app/models/` (if using DB)
3. Implement CRUD in `app/crud/` (if using DB)
4. Add route in `app/api/`

**Add authentication:**
1. Install dependencies: `python-jose passlib[bcrypt]`
2. Create security utilities in `app/core/security.py`
3. Add User model and auth routes
4. Protect routes with `Depends(get_current_user)`

**Add testing:**
1. Install: `pytest httpx`
2. Create `tests/conftest.py` with fixtures
3. Write tests in `tests/test_*.py`
4. Run: `pytest`

**Deploy with Docker:**
1. Add Dockerfile and docker-compose.yml from production template
2. Build: `docker-compose build`
3. Run: `docker-compose up`

## Resources

- **Scripts:**
  - `create_project.py` - Interactive project scaffolding
  - `generate_crud.py` - Generate CRUD operations for models

- **Templates:**
  - `assets/basic/` - Simple API starter
  - `assets/with-database/` - API with database
  - `assets/production/` - Production setup

- **References:**
  - `database.md` - Database integration guide
  - `authentication.md` - Auth patterns
  - `testing.md` - Testing strategies
  - `deployment.md` - Deployment guide
  - `best-practices.md` - Project structure and patterns

Load references as needed for detailed guidance on specific topics.
