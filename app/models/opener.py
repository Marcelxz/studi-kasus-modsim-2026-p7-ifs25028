from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.extensions import Base

# --- 1. TABEL INDUK (Harus di Atas) ---
class OpenerRequest(Base):
    __tablename__ = "opener_requests"

    id = Column(Integer, primary_key=True)
    letter_type = Column(String(50), nullable=False)
    recipient = Column(String(100), nullable=False)
    context = Column(Text, nullable=False)
    tone = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relasi ke tabel Opener
    openers = relationship("Opener", back_populates="request_info", cascade="all, delete-orphan")

# --- 2. TABEL ANAK (Harus di Bawah) ---
class Opener(Base):
    __tablename__ = "openers"

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    request_id = Column(Integer, ForeignKey("opener_requests.id"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relasi balik ke OpenerRequest
    request_info = relationship("OpenerRequest", back_populates="openers")