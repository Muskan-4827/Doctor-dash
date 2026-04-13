from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine

import logging
logging.basicConfig(level=logging.INFO)

import app.models.patient
import app.models.media
import app.models.user

from app.api import patient_api, media_api, auth_api

# ✅ CREATE APP FIRST
app = FastAPI()

# ✅ THEN middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ THEN DB
Base.metadata.create_all(bind=engine)

# ✅ THEN routers
app.include_router(patient_api.router)
app.include_router(media_api.router)
app.include_router(auth_api.router)

# ✅ THEN endpoints
@app.get("/")
def home():
    return {"msg": "Doctor Dash Running"}