# 💳 Stripe Clone PRO

Sistema de pagos backend inspirado en Stripe, construido con FastAPI y arquitectura moderna orientada a eventos.

---

## 🚀 Features

- Creación de pagos con idempotencia (evita duplicados)
- Estados de transacción: `pending`, `completed`, `failed`
- Webhooks seguros con firma HMAC SHA256
- Protección contra replay attacks (timestamp validation)
- Procesamiento asíncrono con Celery + Redis
- Retries automáticos con backoff exponencial
- Dead Letter Queue (manejo de eventos fallidos)
- Arquitectura event-driven (desacoplada)
- Health check para monitoreo

---

## 🧱 Stack

- FastAPI
- SQLAlchemy
- SQLite (dev) / PostgreSQL (prod recomendado)
- Celery
- Redis

---

## 🔄 Flujo del sistema

# 💳 Stripe Clone PRO

Sistema de pagos backend inspirado en Stripe, construido con FastAPI y arquitectura moderna orientada a eventos.

---

## 🚀 Features

- Creación de pagos con idempotencia (evita duplicados)
- Estados de transacción: `pending`, `completed`, `failed`
- Webhooks seguros con firma HMAC SHA256
- Protección contra replay attacks (timestamp validation)
- Procesamiento asíncrono con Celery + Redis
- Retries automáticos con backoff exponencial
- Dead Letter Queue (manejo de eventos fallidos)
- Arquitectura event-driven (desacoplada)
- Health check para monitoreo

---

## 🧱 Stack

- FastAPI
- SQLAlchemy
- SQLite (dev) / PostgreSQL (prod recomendado)
- Celery
- Redis

---

## 🔄 Flujo del sistema

Client → API → Webhook → Queue → Worker → DB

---

## ⚙️ Instalación

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

```
