from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.patient import Patient
from app.core.security import get_current_user, check_access

router = APIRouter(prefix="/patients")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_patient(name: str, disease: str, db: Session = Depends(get_db)):
    user = get_current_user()
    p = Patient(name=name, disease=disease, doctor_id=user["id"])
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@router.get("/")
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()

@router.get("/search")
def search(name: str = "", disease: str = "", db: Session = Depends(get_db)):
    query = db.query(Patient)
    if name:
        query = query.filter(Patient.name.ilike(f"%{name}%"))
    if disease:
        query = query.filter(Patient.disease.ilike(f"%{disease}%"))
    return query.all()
@router.put("/{id}")
def update_patient(id: int, name: str, db: Session = Depends(get_db)):
    p = db.query(Patient).get(id)
    p.name = name
    db.commit()
    return p

@router.delete("/{id}")
def delete_patient(id: int, db: Session = Depends(get_db)):
    db.query(Patient).filter_by(id=id).delete()
    db.commit()
    return {"msg": "Deleted"}
@router.get("/search")
def search(name: str = "", disease: str = "", db: Session = Depends(get_db)):
    query = db.query(Patient)

    if name:
        query = query.filter(Patient.name.ilike(f"%{name}%"))
    if disease:
        query = query.filter(Patient.disease.ilike(f"%{disease}%"))

    return query.all()