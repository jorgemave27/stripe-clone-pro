"""
Webhook con verificación de firma + idempotencia + lógica REAL (update payment)
"""

from fastapi import APIRouter, Request, HTTPException
from sqlalchemy.orm import Session

from .security import verify_signature
from .database import SessionLocal
from .models import ProcessedEvent, Payment

router = APIRouter()


@router.post("/webhook")
async def receive_webhook(request: Request):
    """
    Endpoint seguro de webhook
    """

    # =====================================
    # 🔥 1. Obtener payload RAW (clave para firma)
    # =====================================
    payload = await request.body()

    # =====================================
    # 🔥 2. Obtener firma del header
    # =====================================
    signature = request.headers.get("X-Signature")

    if not signature:
        raise HTTPException(status_code=400, detail="Missing signature")

    # =====================================
    # 🔥 3. Verificar firma
    # =====================================
    if not verify_signature(payload, signature):
        raise HTTPException(status_code=400, detail="Invalid signature")

    # =====================================
    # 🔥 4. Parsear JSON
    # =====================================
    data = await request.json()

    event_id = data.get("id")
    event_type = data.get("event")
    payment_id = data.get("payment_id")  # 🔥 CLAVE NUEVA

    if not event_id:
        raise HTTPException(status_code=400, detail="Missing event id")

    if not payment_id:
        raise HTTPException(status_code=400, detail="Missing payment_id")

    # =====================================
    # 🔥 DB session
    # =====================================
    db: Session = SessionLocal()

    try:
        # =====================================
        # 🔒 5. IDEMPOTENCIA (CRÍTICO)
        # =====================================
        existing_event = (
            db.query(ProcessedEvent)
            .filter_by(event_id=event_id)
            .first()
        )

        if existing_event:
            return {"status": "already processed"}

        # Guardar evento procesado
        new_event = ProcessedEvent(event_id=event_id)
        db.add(new_event)

        # =====================================
        # 💰 6. LÓGICA REAL (UPDATE PAYMENT)
        # =====================================

        # 🔥 convertir "pay_1" → 1
        try:
            payment_numeric_id = int(payment_id.split("_")[1])
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid payment_id format")

        payment = db.query(Payment).filter_by(id=payment_numeric_id).first()

        if not payment:
            raise HTTPException(status_code=404, detail="Payment not found")

        # 🔥 actualizar estado
        if event_type == "payment.succeeded":
            payment.status = "completed"

        elif event_type == "payment.failed":
            payment.status = "failed"

        else:
            # opcional: ignorar eventos desconocidos
            return {"status": "ignored"}

        # =====================================
        # 💾 7. COMMIT
        # =====================================
        db.commit()

    finally:
        db.close()

    print("✅ Webhook procesado:", data)

    return {"status": "processed"}