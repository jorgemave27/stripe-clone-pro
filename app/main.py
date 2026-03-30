"""
API principal de pagos
"""

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from .schemas import PaymentCreate, PaymentResponse
from .service import process_payment
from .webhooks import router as webhook_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Stripe Clone PRO")

# 🔥 DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/payments", response_model=PaymentResponse)
def create_payment(data: PaymentCreate, db: Session = Depends(get_db)):
    """
    Crear un pago
    """
    return process_payment(db, data.amount, data.idempotency_key)


# 🔥 webhook endpoint
app.include_router(webhook_router)