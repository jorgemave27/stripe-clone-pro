"""
Modelos de base de datos
"""

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    # 💰 monto del pago
    amount = Column(Integer, nullable=False)

    # 📊 estado: pending, completed, failed
    status = Column(String, default="pending")

    # 🔒 idempotency key (evita duplicados)
    idempotency_key = Column(String, unique=True, index=True)

    created_at = Column(DateTime, default=datetime.utcnow)


class ProcessedEvent(Base):
    """
    Eventos ya procesados (idempotencia de webhooks)
    """
    __tablename__ = "processed_events"

    id = Column(Integer, primary_key=True, index=True)

    # ID único del evento (Stripe-style)
    event_id = Column(String, unique=True, index=True)

    created_at = Column(DateTime, default=datetime.utcnow)


class FailedEvent(Base):
    """
    💀 Dead Letter Queue (eventos que fallaron después de retries)
    """
    __tablename__ = "failed_events"

    id = Column(Integer, primary_key=True)

    # payment relacionado
    payment_id = Column(Integer)

    # tipo de evento
    event_type = Column(String)

    # error ocurrido
    error = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)