from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import SessionLocal
from app.models.activity import Activity
from app.schemas.activity import ActivityCreate, ActivityResponse

router = APIRouter()  # ? ָֿזה prefix

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/', response_model=ActivityResponse)
def create_activity(data: ActivityCreate, db: Session = Depends(get_db)):
    existing = db.query(Activity).filter(Activity.name == data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail='Activity name already exists')

    activity = Activity(name=data.name, is_active=True)
    db.add(activity)
    db.commit()
    db.refresh(activity)
    return activity

@router.get('/', response_model=List[ActivityResponse])
def list_activities(db: Session = Depends(get_db)):
    return db.query(Activity).filter(Activity.is_active == True).all()

@router.put('/{activity_id}/disable', response_model=ActivityResponse)
def disable_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail='Activity not found')

    activity.is_active = False
    db.commit()
    db.refresh(activity)
    return activity
