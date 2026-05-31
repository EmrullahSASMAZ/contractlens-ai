from app.database.base import Base
from app.database.db import engine

from app.models.contract_model import Contract
from app.models.clause_model import ContractClause


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully.")