"""
Tasks de Celery (procesamiento en background)

Incluye:
- retries automáticos
- backoff exponencial
- manejo de errores real
- dead letter queue
"""

from app.celery_app import celery_app
from app.database import SessionLocal
from app.models import Payment, FailedEvent


@celery_app.task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 5},
)
def process_payment_event(self, payment_id: int, event_type: str):
    """
    Procesa eventos de pago en background
    """

    print(f"⚙️ Procesando: payment_id={payment_id}, event={event_type}")

    db = SessionLocal()

    try:
        # =====================================
        # 🔍 Buscar payment
        # =====================================
        payment = db.query(Payment).filter_by(id=payment_id).first()

        if not payment:
            raise Exception("Payment no encontrado")

        # =====================================
        # 💰 Actualizar estado
        # =====================================
        if event_type == "payment.succeeded":
            payment.status = "completed"

        elif event_type == "payment.failed":
            payment.status = "failed"

        else:
            print("⚠️ Evento no manejado")
            return

        # =====================================
        # 💾 Guardar cambios
        # =====================================
        db.commit()

        print("✅ Payment actualizado correctamente")

    except Exception as e:
        print("💥 Error en task:", str(e))

        # =====================================
        # 💀 Guardar en Dead Letter Queue
        # =====================================
        failed = FailedEvent(
            payment_id=payment_id,
            event_type=event_type,
            error=str(e)
        )

        db.add(failed)
        db.commit()

        # 🔥 relanza error para retry
        raise e

    finally:
        db.close()