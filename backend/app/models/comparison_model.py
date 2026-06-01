from sqlalchemy import Column, Integer, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class Comparison(Base):
    __tablename__ = "comparisons"

    id = Column(Integer, primary_key=True, index=True)

    contract_a_id = Column(
        Integer,
        ForeignKey("contracts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    contract_b_id = Column(
        Integer,
        ForeignKey("contracts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    similarity_score = Column(Float, nullable=False)

    common_word_count = Column(Integer, nullable=False, default=0)
    different_word_count = Column(Integer, nullable=False, default=0)

    summary = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    contract_a = relationship(
        "Contract",
        foreign_keys=[contract_a_id]
    )

    contract_b = relationship(
        "Contract",
        foreign_keys=[contract_b_id]
    )
    
    results = relationship(
    "ComparisonResult",
    cascade="all, delete-orphan"
)