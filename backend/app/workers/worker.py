from celery import Celery
import time

celery = Celery("worker", broker="redis://redis:6379/0")

@celery.task
def process_media(media_id):
    from app.database import SessionLocal
    from app.models.media import Media

    db = SessionLocal()
    media = db.query(Media).get(media_id)

    media.status = "PROCESSING"
    db.commit()

    time.sleep(5)

    media.status = "COMPLETED"
    db.commit()