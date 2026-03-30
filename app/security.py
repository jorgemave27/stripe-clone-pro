"""
Firma de webhooks estilo Stripe (HMAC + timestamp)
"""

import hmac
import hashlib
import time

WEBHOOK_SECRET = "super_secret_key"

# ⏱ tolerancia de tiempo (5 min)
TOLERANCE = 300


def generate_signature(payload: bytes) -> str:
    """
    Genera firma con timestamp (formato tipo Stripe)
    """

    timestamp = str(int(time.time()))

    signed_payload = f"{timestamp}.{payload.decode()}".encode()

    signature = hmac.new(
        WEBHOOK_SECRET.encode(),
        signed_payload,
        hashlib.sha256
    ).hexdigest()

    return f"t={timestamp},v1={signature}"


def verify_signature(payload: bytes, header_signature: str) -> bool:
    """
    Verifica firma + protege contra replay attacks
    """

    try:
        parts = dict(item.split("=") for item in header_signature.split(","))

        timestamp = parts.get("t")
        received_signature = parts.get("v1")

        if not timestamp or not received_signature:
            return False

        # ⏱ validar ventana de tiempo
        current_time = int(time.time())
        if abs(current_time - int(timestamp)) > TOLERANCE:
            return False

        # 🔐 reconstruir firma
        signed_payload = f"{timestamp}.{payload.decode()}".encode()

        expected_signature = hmac.new(
            WEBHOOK_SECRET.encode(),
            signed_payload,
            hashlib.sha256
        ).hexdigest()

        return hmac.compare_digest(expected_signature, received_signature)

    except Exception:
        return False