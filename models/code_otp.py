# models/CodeOtp.py

from sqlalchemy import Column, String, DateTime, Boolean, ForeignKey,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta
import uuid

from models.defual.timeBase import TimestampMixin
from Database import Base


class CodeOtp(TimestampMixin, Base):
    __tablename__ = "code_otps"

    otp_id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False
    )

    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    code = Column(
        String(10),
        nullable=False
    )

    start_date = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    expired_at = Column(
        DateTime,
        default=lambda: datetime.utcnow() + timedelta(minutes=5),
        nullable=False
    )

    is_used = Column(
        Boolean,
        default=False,
        nullable=False
    )

    attempt_count = Column(
        Integer,
        default=0,
        nullable=False
    )

    user = relationship(
        "User",
        back_populates="code_otps"
    )