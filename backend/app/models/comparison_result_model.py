from sqlalchemy import Column, Integer, Float, Text, DateTime, ForeignKey, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class ComparisonResult(Base):
    __tablename__ = "comparison_results"

    id = Column(Integer, primary_key=True, index=True)

    comparison_id = Column(
        Integer,
        ForeignKey("comparisons.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    clause_a_id = Column(
        Integer,
        ForeignKey("contract_clauses.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    clause_b_id = Column(
        Integer,
        ForeignKey("contract_clauses.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    similarity_score = Column(Float, nullable=False)

    match_status = Column(String(50), nullable=False)
    risk_level = Column(String(50), nullable=False)

    difference_summary = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    comparison = relationship("Comparison")
    clause_a = relationship("ContractClause", foreign_keys=[clause_a_id])
    clause_b = relationship("ContractClause", foreign_keys=[clause_b_id])