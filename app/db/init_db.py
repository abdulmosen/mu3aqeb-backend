from app.db.session import engine
from app.db.base import Base
from app.models.institution import Institution

def init_db():
    Base.metadata.create_all(bind=engine)
