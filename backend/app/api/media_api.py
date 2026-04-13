from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.media import Media
from app.workers.worker import process_media

router = APIRouter(prefix="/media")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/upload")
def upload(file: UploadFile = File(...), db: Session = Depends(get_db)):
    path = f"/tmp/{file.filename}"
    with open(path, "wb") as f:
        f.write(file.file.read())

    media = Media(file_path=path, status="PENDING")
    db.add(media)
    db.commit()
    db.refresh(media)

    process_media.delay(media.id)
    return media

@router.get("/")
def get_media(db: Session = Depends(get_db)):
    return db.query(Media).all()