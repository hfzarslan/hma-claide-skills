#!/usr/bin/env python3
"""
FastAPI Project Scaffolding Script

Creates a new FastAPI project from templates.
"""

import os
import shutil
import sys
from pathlib import Path


def copy_template(template_name: str, destination: str):
    """Copy a template to the destination directory."""
    script_dir = Path(__file__).parent
    template_dir = script_dir.parent / "assets" / template_name

    if not template_dir.exists():
        print(f"Error: Template '{template_name}' not found at {template_dir}")
        sys.exit(1)

    dest_path = Path(destination)
    if dest_path.exists():
        response = input(f"Directory '{destination}' already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Aborted.")
            sys.exit(0)
        shutil.rmtree(dest_path)

    shutil.copytree(template_dir, dest_path)
    print(f"\n✅ Created FastAPI project at: {dest_path}")
    print(f"\nNext steps:")
    print(f"  cd {destination}")
    print(f"  python -m venv venv")
    print(f"  source venv/bin/activate  # On Windows: venv\\Scripts\\activate")
    print(f"  pip install -r requirements.txt")

    if template_name == "production":
        print(f"  cp .env.example .env")
        print(f"  # Edit .env with your configuration")

    print(f"  fastapi dev main.py")


def main():
    print("FastAPI Project Generator\n")
    print("Available templates:")
    print("  1. basic          - Simple REST API (in-memory storage)")
    print("  2. with-database  - API with SQLAlchemy and database")
    print("  3. production     - Full production setup (auth, testing, Docker)")

    template_choice = input("\nChoose template (1-3): ").strip()

    template_map = {
        "1": "basic",
        "2": "with-database",
        "3": "production"
    }

    template_name = template_map.get(template_choice)
    if not template_name:
        print("Invalid choice. Please select 1, 2, or 3.")
        sys.exit(1)

    default_name = f"my-fastapi-{template_name}-app"
    project_name = input(f"\nProject name [{default_name}]: ").strip() or default_name

    copy_template(template_name, project_name)


if __name__ == "__main__":
    main()
