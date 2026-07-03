from sqlalchemy import Column, String, Text, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.schema import ForeignKey
from app.core.base_model import BaseModel

class Message(BaseModel):
    __tablename__ = "messages"

    conversation_id = Column(UUID(as_uuid=True), ForeignKey('conversations.id', ondelete='CASCADE'), nullable=False)
    direction = Column(String(10), nullable=False)
    content = Column(Text)
    meta_message_id = Column(String(255), unique=True, nullable=True)
    status = Column(String(20), default='RECEIVED')
    sent_at = Column(DateTime(timezone=True), server_default=func.now())