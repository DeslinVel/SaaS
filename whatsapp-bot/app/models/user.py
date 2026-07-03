from sqlalchemy import Column, String, Boolean
from app.core.base_model import BaseModel

class User(BaseModel):
    __tablename__ = "users"

    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(100))
    role = Column(String(20), default="VIEWER")
    is_active = Column(Boolean, default=True)