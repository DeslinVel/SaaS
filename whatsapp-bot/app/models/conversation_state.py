from sqlalchemy import Column, String, JSON, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.schema import ForeignKey, UniqueConstraint
from app.core.base_model import BaseModel

class ConversationState(BaseModel):
    __tablename__ = "conversation_states"

    customer_id = Column(UUID(as_uuid=True), ForeignKey('customers.id', ondelete='CASCADE'), nullable=False)
    current_state = Column(String(50), nullable=False, default='IDLE')
    context_json = Column(JSON, default={})
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        UniqueConstraint('tenant_id', 'customer_id', name='unique_tenant_customer_state'),
    )