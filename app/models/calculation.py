from sqlalchemy import Column, Integer, String, Float, ForeignKey, JSON, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base


class Calculation(Base):
    __tablename__ = "calculations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )
    operation = Column(String(30), nullable=False)
    operands = Column(JSON, nullable=False)
    result = Column(Float, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    user = relationship("User", back_populates="calculations")
