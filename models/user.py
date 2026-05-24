from sqlalchemy import Column, String
import uuid

from sqlalchemy.dialects.postgresql import UUID

from sqlalchemy.orm import relationship

from models.defual.timeBase import TimestampMixin
from Database import Base


class User(TimestampMixin, Base):

    __tablename__ = "users"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        unique=True,
        nullable=False
    )

    name = Column(String(255), nullable=False)

    phone_number = Column(
        String(20),
        nullable=False,
        unique=True
    )

    code_country = Column(
        String(10),
        nullable=False
    )

    email_bind = Column(
        String(100),
        nullable=True
    )

    image_url = Column(
        String(255),
        nullable=True
    )


    # Relationship of Table
    user_role = relationship(
        "UserRole",
        back_populates="user"
    )

    code_otps = relationship(
    "CodeOtp",
    back_populates="user",
    cascade="all, delete"
    )

    user_locations = relationship(
    "UserLocation",
    back_populates="user",
    cascade="all, delete"
    )