"""
Schemas de entrada y salida
"""

from pydantic import BaseModel


class PaymentCreate(BaseModel):
    amount: int
    idempotency_key: str


class PaymentResponse(BaseModel):
    id: int
    amount: int
    status: str

    class Config:
        from_attributes = True