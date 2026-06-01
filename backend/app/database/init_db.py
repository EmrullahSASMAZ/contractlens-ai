from app.database.base import Base
from app.database.db import engine

from app.models.contract_model import Contract
from app.models.clause_model import ContractClause
from app.models.comparison_model import Comparison
from app.models.comparison_result_model import ComparisonResult


def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully.")