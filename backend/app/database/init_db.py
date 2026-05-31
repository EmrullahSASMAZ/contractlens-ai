from app.database.base import Base
from app.database.db import engine

from app.models.contract_model import Contract


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully.")