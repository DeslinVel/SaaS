from sqlalchemy import Column, String, Boolean
from app.core.base_model import BaseModel

class Tenant(BaseModel):
    __tablename__ = "tenants"

    tenant_id = Column(String(50), unique=True, nullable=False, index=True)
    company_name = Column(String(200), nullable=False)
    wa_phone_id = Column(String(50), unique=True, nullable=False)
    tier = Column(String(20), default="starter")
    is_active = Column(Boolean, default=True)