"""
API principal de pagos
"""

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import Base, engine, SessionLocal
from .schemas import PaymentCreate, PaymentResponse
from .service import process_payment
from .webhooks import router as webhook_router

# 🔥 Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Stripe Clone PRO")


# =====================================
# 🔥 Dependency de DB
# =====================================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =====================================
# 💰 Crear pago
# =====================================
@app.post("/payments", response_model=PaymentResponse)
def create_payment(data: PaymentCreate, db: Session = Depends(get_db)):
    """
    Crear un pago con idempotencia
    """
    return process_payment(db, data.amount, data.idempotency_key)


# =====================================
# ❤️ Health check (PRO)
# =====================================
@app.get("/health")
def health():
    return {"status": "ok"}


# =====================================
# 🔥 Webhook
# =====================================
app.include_router(webhook_router)