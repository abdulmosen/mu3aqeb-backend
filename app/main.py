from fastapi import FastAPI
from app.database import Base, engine

from app.routers.activities import router as activities_router
from app.routers.institutions import router as institutions_router

app = FastAPI(
    title="Mu3aqeb Backend",
    version="1.0.0",
    description="Backend API for Mu3aqeb Platform"
)

# إنشاء الجداول
Base.metadata.create_all(bind=engine)

# Routers
app.include_router(activities_router, prefix="/activities", tags=["Activities"])
app.include_router(institutions_router, prefix="/institutions", tags=["Institutions"])

# Root
@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "Mu3aqeb backend is running"
    }
