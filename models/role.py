from sqlalchemy import Column,String

import uuid

from sqlalchemy.dialects.postgresql import UUID

from models.defual.timeBase import TimestampMixin

from Database import Base

from sqlalchemy.orm import relationship


class Roles(TimestampMixin,Base):
    __tablename__ = "roles"

    id = Column(UUID(as_uuid=True),
                primary_key=True,
                default=uuid.uuid4,
                unique=True,
                nullable=True
                )
    
    role_name = Column(String(50),unique=True,nullable=False)

    acronym = Column(String(20),unique=True,nullable=True)

    user_role = relationship(
        "UserRole",
        back_populates="role"
    )
    
