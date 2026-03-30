"""
Webhook con verificación de firma (nivel empresa)
"""

from fastapi import APIRouter, Request, HTTPException
from .security import verify_signature

router = APIRouter()


@router.post("/webhook")
async def receive_webhook(request: Request):
    """
    Endpoint seguro de webhook
    """

    # 🔥 1. Obtener payload RAW
    payload = await request.body()

    # 🔥 2. Obtener firma del header
    signature = request.headers.get("X-Signature")

    if not signature:
        raise HTTPException(status_code=400, detail="Missing signature")

    # 🔥 3. Verificar firma
    if not verify_signature(payload, signature):
        raise HTTPException(status_code=400, detail="Invalid signature")

    # 🔥 4. Procesar evento
    data = await request.json()

    print("✅ Webhook válido:", data)

    return {"status": "verified"}