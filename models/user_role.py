from sqlalchemy import Column, String,ForeignKey

import uuid 

from sqlalchemy.dialects.postgresql import UUID

from models.defual.timeBase import TimestampMixin

from sqlalchemy.orm import relationship

from Database import Base


class UserRole(Base,TimestampMixin):

    __tablename__ = "user_roles"

    id = Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4,unique=True,nullable=False)


    user_id = Column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
        )
    
    role_id = Column(
        UUID(as_uuid=True),
        ForeignKey("roles.id"),
        nullable=False
        )
    
    user = relationship(
        "User",
        back_populates="user_role"
    )

    role = relationship(
        "Roles",
        back_populates="user_role"
    )



    
    
