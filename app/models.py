"""
Modelo de pagos
"""

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    # monto del pago
    amount = Column(Integer)

    # estado: pending, success, failed
    status = Column(String, default="pending")

    # idempotency key
    idempotency_key = Column(String, unique=True)

    created_at = Column(DateTime, default=datetime.utcnow)