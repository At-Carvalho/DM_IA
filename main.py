
import fastapi
import sqlalchemy
import psycopg
import httpx
import pydantic
import pytest


def main():
    print("AI Dungeon Master")
    print("-------------------------")
    print(f"FastAPI: {fastapi.__version__}")
    print(f"SQLAlchemy: {sqlalchemy.__version__}")
    print(f"Psycopg: {psycopg.__version__}")
    print(f"HTTPX: {httpx.__version__}")
    print(f"Pydantic: {pydantic.__version__}")
    print(f"Pytest: {pytest.__version__}")
    print("-------------------------")
    print("Dependencias carregadas com sucesso!")


if __name__ == "__main__":
    main()
