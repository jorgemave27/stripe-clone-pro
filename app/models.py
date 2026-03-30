"""
Modelos de base de datos
"""

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    # monto del pago
    amount = Column(Integer, nullable=False)

    # estado: pending, completed, failed
    status = Column(String, default="pending")

    # idempotency key (para evitar pagos duplicados desde API)
    idempotency_key = Column(String, unique=True, index=True)

    created_at = Column(DateTime, default=datetime.utcnow) 


# eventos procesados (CLAVE para webhooks)
class ProcessedEvent(Base):
    __tablename__ = "processed_events"

    id = Column(Integer, primary_key=True, index=True)

    # id del evento enviado por Stripe (o simulación)
    event_id = Column(String, unique=True, index=True)

    created_at = Column(DateTime, default=datetime.utcnow)