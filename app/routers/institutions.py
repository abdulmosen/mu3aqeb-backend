from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.deps import get_db
from app.models.institution import Institution
from app.models.activity import Activity
from app.schemas.institution import InstitutionCreate, InstitutionResponse
from app.schemas.institution_update import InstitutionUpdate

router = APIRouter(tags=['Institutions'])

@router.post('/', response_model=InstitutionResponse)
def create_institution(data: InstitutionCreate, db: Session = Depends(get_db)):
    activities = []
    if data.activities:
        activities = db.query(Activity).filter(Activity.id.in_(data.activities)).all()

    institution = Institution(
        name=data.name,
        owner_name=data.owner_name,
        phone=data.phone,
        email=data.email,
        is_active=True,
        activities=activities
    )

    db.add(institution)
    db.commit()
    db.refresh(institution)
    return institution


@router.get('/', response_model=List[InstitutionResponse])
def list_institutions(db: Session = Depends(get_db)):
    return db.query(Institution).all()


@router.put('/{institution_id}', response_model=InstitutionResponse)
def update_institution(
    institution_id: int,
    data: InstitutionUpdate,
    db: Session = Depends(get_db)
):
    institution = db.query(Institution).filter(Institution.id == institution_id).first()
    if not institution:
        raise HTTPException(status_code=404, detail='Institution not found')

    if data.activities is not None:
        institution.activities = db.query(Activity).filter(
            Activity.id.in_(data.activities)
        ).all()

    for key, value in data.dict(exclude_unset=True, exclude={'activities'}).items():
        setattr(institution, key, value)

    db.commit()
    db.refresh(institution)
    return institution
