from jose import jwt
from datetime import datetime, timedelta

SECRET = "secret"

def create_token(data: dict):
    data["exp"] = datetime.utcnow() + timedelta(hours=2)
    return jwt.encode(data, SECRET, algorithm="HS256")

def get_current_user():
    return {"id": 1, "role": "admin"}

def check_access(user, patient):
    if user["role"] == "admin":
        return True
    if user["role"] == "doctor" and patient.doctor_id == user["id"]:
        return True
    raise Exception("Unauthorized")