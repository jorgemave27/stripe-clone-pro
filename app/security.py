"""
Firma de webhooks con HMAC (como Stripe)

Esto asegura que el request viene de una fuente confiable
"""

import hmac
import hashlib

# 🔥 secreto compartido (en producción va en ENV)
WEBHOOK_SECRET = "super_secret_key"


def generate_signature(payload: bytes) -> str:
    """
    Genera firma HMAC SHA256 del payload
    """

    signature = hmac.new(
        key=WEBHOOK_SECRET.encode(),
        msg=payload,
        digestmod=hashlib.sha256
    ).hexdigest()

    return signature


def verify_signature(payload: bytes, received_signature: str) -> bool:
    """
    Verifica que la firma sea válida
    """

    expected_signature = generate_signature(payload)

    # 🔥 compare_digest evita timing attacks
    return hmac.compare_digest(expected_signature, received_signature)