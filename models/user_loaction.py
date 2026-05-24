from sqlalchemy import Column, Text, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from models.defual.timeBase import TimestampMixin
from Database import Base


class UserLocation(TimestampMixin, Base):
    __tablename__ = "user_locations"

    location_id = Column(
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

    longitude = Column(
        Numeric(10, 7),
        nullable=False
    )

    latitude = Column(
        Numeric(10, 7),
        nullable=False
    )

    description = Column(
        Text,
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="user_locations"
    )