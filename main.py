# backend/main.py
from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional
import pytesseract
from PIL import Image
import io, uuid
from datetime import datetime

# Import our Firebase connection
from firebase_admin import db, auth_client, bucket

app = FastAPI(title='DVX Health Records API')

# Allow your Next.js frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # your Next.js URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer()

# ─── Helper: verify Firebase ID token ─────────────────
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Call this in any route that needs the user to be logged in."""
    try:
        decoded = auth_client.verify_id_token(credentials.credentials)
        return decoded
    except Exception:
        raise HTTPException(status_code=401, detail='Invalid or expired token')

# ─── Helper: write to system_logs collection ──────────
def write_log(user_email: str, action: str, target: str, status: str):
    db.collection("system_logs").add({
        "user": user_email,
        "action": action,
        "target": target,
        "status": status,
        "timestamp": datetime.utcnow(),
    })
