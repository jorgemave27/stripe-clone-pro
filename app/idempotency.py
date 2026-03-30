"""
Manejo de idempotencia (clave en sistemas de pago)

Evita que se procese dos veces el mismo pago
"""

from sqlalchemy.orm import Session
from .models import Payment


def check_idempotency(db: Session, key: str):
    """
    Si ya existe un pago con esa key, lo devuelve
    """
    return db.query(Payment).filter(Payment.idempotency_key == key).first()