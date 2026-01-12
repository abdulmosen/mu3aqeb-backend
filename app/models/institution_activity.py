from sqlalchemy import Table, Column, Integer, ForeignKey
from app.db.base import Base

institution_activity = Table(
    'institution_activities',
    Base.metadata,
    Column('institution_id', Integer, ForeignKey('institutions.id'), primary_key=True),
    Column('activity_id', Integer, ForeignKey('activities.id'), primary_key=True),
)
