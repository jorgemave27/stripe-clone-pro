"""
Simulación de webhook (como Stripe)

Aquí recibirías eventos externos
"""

from fastapi import APIRouter

router = APIRouter()


@router.post("/webhook")
def receive_webhook(payload: dict):
    """
    Recibe eventos externos (simulado)
    """
    print("Webhook recibido:", payload)
    return {"status": "ok"}