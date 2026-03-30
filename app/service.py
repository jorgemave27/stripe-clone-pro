"""
Lógica de negocio de pagos
"""

import random
from sqlalchemy.orm import Session
from .models import Payment
from .idempotency import check_idempotency


def process_payment(db: Session, amount: int, idempotency_key: str):
    """
    Procesa un pago simulado
    """

    # 🔥 1. Revisar idempotencia
    existing = check_idempotency(db, idempotency_key)
    if existing:
        return existing

    # 🔥 2. Simular resultado del pago
    status = random.choice(["success", "failed"])

    payment = Payment(
        amount=amount,
        status=status,
        idempotency_key=idempotency_key
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment