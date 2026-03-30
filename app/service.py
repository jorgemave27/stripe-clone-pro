"""
Lógica de pagos
"""

from sqlalchemy.orm import Session
from .models import Payment


def process_payment(db: Session, amount: int, idempotency_key: str):
    """
    Crear pago con idempotencia
    """

    # =====================================
    # 🔒 1. Idempotencia
    # =====================================
    existing_payment = (
        db.query(Payment)
        .filter_by(idempotency_key=idempotency_key)
        .first()
    )

    if existing_payment:
        return existing_payment

    # =====================================
    # 💰 2. Crear nuevo pago (SIEMPRE pending)
    # =====================================
    new_payment = Payment(
        amount=amount,
        status="pending",  # 🔥 CLAVE: no debe ser failed
        idempotency_key=idempotency_key
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment