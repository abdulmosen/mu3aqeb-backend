from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base
from app.models.institution_activity import institution_activity

class Institution(Base):
    __tablename__ = 'institutions'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    owner_name = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)

    activities = relationship(
        'Activity',
        secondary=institution_activity,
        back_populates='institutions'
    )
