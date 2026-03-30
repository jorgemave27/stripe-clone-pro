# 💳 Stripe Clone PRO

Sistema de pagos inspirado en Stripe, construido con FastAPI.

## 🚀 Features

- Creación de pagos
- Idempotencia (evita duplicados)
- Estados de transacción (success / failed)
- Webhooks simulados
- Arquitectura por capas

## 🧱 Stack

- FastAPI
- SQLAlchemy
- SQLite
- Python

## ▶️ Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
