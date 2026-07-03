from sqlalchemy import Column, String
from sqlalchemy.schema import UniqueConstraint
from app.core.base_model import BaseModel

class Customer(BaseModel):
    __tablename__ = "customers"

    phone_number = Column(String(20), nullable=False)

    __table_args__ = (
        UniqueConstraint('tenant_id', 'phone_number', name='unique_tenant_phone'),
    )