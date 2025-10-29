from sqlalchemy import Column, Integer, String, DateTime, func, UniqueConstraint
from app.db.session import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String(255), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    display_name = Column(String(100), nullable=False)
    created_at = Column(DateTime(timezone=True,), server_default=func.now())
    __table_args__ = (UniqueConstraint("email"),)