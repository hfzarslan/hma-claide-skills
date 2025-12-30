#!/usr/bin/env python3
"""
FastAPI CRUD Generator

Generates CRUD operations for a given model.
"""

import sys
from pathlib import Path


def to_snake_case(name: str) -> str:
    """Convert CamelCase to snake_case."""
    import re
    return re.sub(r'(?<!^)(?=[A-Z])', '_', name).lower()


def generate_crud_functions(model_name: str, fields: list) -> str:
    """Generate CRUD functions for a model."""
    snake_name = to_snake_case(model_name)
    fields_str = ", ".join([f"{field}: {field_type}" for field, field_type in fields])

    return f'''"""
CRUD operations for {model_name}
"""

from sqlalchemy.orm import Session
from app.models.{snake_name} import {model_name}
from app.schemas.{snake_name} import {model_name}Create, {model_name}Update


def get_{snake_name}(db: Session, {snake_name}_id: int):
    """Get a {snake_name} by ID."""
    return db.query({model_name}).filter({model_name}.id == {snake_name}_id).first()


def get_{snake_name}s(db: Session, skip: int = 0, limit: int = 100):
    """Get all {snake_name}s with pagination."""
    return db.query({model_name}).offset(skip).limit(limit).all()


def create_{snake_name}(db: Session, {snake_name}: {model_name}Create):
    """Create a new {snake_name}."""
    db_{snake_name} = {model_name}(**{snake_name}.dict())
    db.add(db_{snake_name})
    db.commit()
    db.refresh(db_{snake_name})
    return db_{snake_name}


def update_{snake_name}(db: Session, {snake_name}_id: int, {snake_name}: {model_name}Update):
    """Update an existing {snake_name}."""
    db_{snake_name} = db.query({model_name}).filter({model_name}.id == {snake_name}_id).first()
    if db_{snake_name}:
        update_data = {snake_name}.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_{snake_name}, key, value)
        db.commit()
        db.refresh(db_{snake_name})
    return db_{snake_name}


def delete_{snake_name}(db: Session, {snake_name}_id: int):
    """Delete a {snake_name}."""
    db_{snake_name} = db.query({model_name}).filter({model_name}.id == {snake_name}_id).first()
    if db_{snake_name}:
        db.delete(db_{snake_name})
        db.commit()
    return db_{snake_name}
'''


def generate_router(model_name: str) -> str:
    """Generate API router for a model."""
    snake_name = to_snake_case(model_name)

    return f'''"""
API routes for {model_name}
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.{snake_name} import {model_name}Create, {model_name}Response, {model_name}Update
from app.crud import {snake_name} as crud_{snake_name}

router = APIRouter()


@router.post("/", response_model={model_name}Response, status_code=201)
def create_{snake_name}({snake_name}: {model_name}Create, db: Session = Depends(get_db)):
    """Create a new {snake_name}."""
    return crud_{snake_name}.create_{snake_name}(db=db, {snake_name}={snake_name})


@router.get("/", response_model=List[{model_name}Response])
def read_{snake_name}s(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all {snake_name}s."""
    return crud_{snake_name}.get_{snake_name}s(db, skip=skip, limit=limit)


@router.get("/{{{{id}}}}", response_model={model_name}Response)
def read_{snake_name}(id: int, db: Session = Depends(get_db)):
    """Get a {snake_name} by ID."""
    db_{snake_name} = crud_{snake_name}.get_{snake_name}(db, {snake_name}_id=id)
    if db_{snake_name} is None:
        raise HTTPException(status_code=404, detail="{model_name} not found")
    return db_{snake_name}


@router.put("/{{{{id}}}}", response_model={model_name}Response)
def update_{snake_name}(id: int, {snake_name}: {model_name}Update, db: Session = Depends(get_db)):
    """Update a {snake_name}."""
    db_{snake_name} = crud_{snake_name}.update_{snake_name}(db, {snake_name}_id=id, {snake_name}={snake_name})
    if db_{snake_name} is None:
        raise HTTPException(status_code=404, detail="{model_name} not found")
    return db_{snake_name}


@router.delete("/{{{{id}}}}")
def delete_{snake_name}(id: int, db: Session = Depends(get_db)):
    """Delete a {snake_name}."""
    db_{snake_name} = crud_{snake_name}.delete_{snake_name}(db, {snake_name}_id=id)
    if db_{snake_name} is None:
        raise HTTPException(status_code=404, detail="{model_name} not found")
    return {{"message": "{model_name} deleted successfully"}}
'''


def main():
    print("FastAPI CRUD Generator\n")

    model_name = input("Model name (e.g., Product, BlogPost): ").strip()
    if not model_name:
        print("Model name is required.")
        sys.exit(1)

    print("\nGenerated CRUD operations:\n")
    print("=" * 80)
    print(generate_crud_functions(model_name, []))
    print("\n" + "=" * 80)
    print("\nGenerated API router:\n")
    print("=" * 80)
    print(generate_router(model_name))
    print("=" * 80)

    print(f"\n✅ Copy the above code to:")
    print(f"   - app/crud/{to_snake_case(model_name)}.py")
    print(f"   - app/api/{to_snake_case(model_name)}.py")


if __name__ == "__main__":
    main()
