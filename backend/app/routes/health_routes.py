from fastapi import APIRouter
from sqlalchemy import text

from app.database.db import engine

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/")
def health_check():
    return {
        "status": "ok",
        "message": "ContractLens AI backend is healthy"
    }


@router.get("/db")
def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "message": "Database connection is healthy"
        }

    except Exception as error:
        return {
            "status": "error",
            "message": "Database connection failed",
            "detail": str(error)
        }