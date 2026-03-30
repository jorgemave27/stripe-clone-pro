"""
Tasks de Celery (procesamiento en background)

Aquí vive la lógica pesada que NO debe correr
dentro del webhook directamente.

Incluye:
- retries automáticos
- backoff exponencial
- manejo de errores real
"""

from app.celery_app import celery_app
from app.database import SessionLocal
from app.models import Payment


@celery_app.task(
    bind=True,  # 🔥 necesario para retries
    autoretry_for=(Exception,),  # 🔥 reintenta en cualquier error
    retry_backoff=True,  # 🔥 backoff exponencial (2s, 4s, 8s...)
    retry_kwargs={"max_retries": 5},  # 🔥 máximo 5 intentos
)
def process_payment_event(self, payment_id: int, event_type: str):
    """
    Procesa eventos de pago en background

    Args:
        payment_id: ID del payment en DB
        event_type: tipo de evento (payment.succeeded / payment.failed)
    """

    print(f"⚙️ Procesando en background: payment_id={payment_id}, event={event_type}")

    # 🔥 abrir sesión DB manual (no usamos Depends aquí)
    db = SessionLocal()

    try:
        # =====================================
        # 🔍 Buscar payment
        # =====================================
        payment = db.query(Payment).filter_by(id=payment_id).first()

        if not payment:
            # 🔥 Esto dispara retry automático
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

        # 🔥 IMPORTANTE: relanzar error para que Celery haga retry
        raise e

    finally:
        db.close()