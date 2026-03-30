import json
from app.security import generate_signature


payload = {
    "id": "evt_3",
    "event": "payment.succeeded",
    "payment_id": "pay_3"
}

# ⚠️ IMPORTANTE: sin espacios extra y mismo orden
payload_bytes = json.dumps(payload, separators=(",", ":")).encode()

# 🔐 Generar firma
signature = generate_signature(payload_bytes)

print("\nSIGNATURE:\n")
print(signature)

print("\nPAYLOAD:\n")
print(payload_bytes.decode())