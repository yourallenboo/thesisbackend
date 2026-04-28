# backend/firebase_admin.py
import os
import firebase_admin
from firebase_admin import credentials, auth, firestore, storage
from dotenv import load_dotenv

load_dotenv()  # reads your .env file

# Only initialise once — avoids duplicate app error
if not firebase_admin._apps:
    cred = credentials.Certificate({
        "type": "service_account",
        "project_id": os.getenv("FIREBASE_PROJECT_ID"),
        "private_key": os.getenv("FIREBASE_PRIVATE_KEY").replace("\\n", "\n"),
        "client_email": os.getenv("FIREBASE_CLIENT_EMAIL"),
        "token_uri": "https://oauth2.googleapis.com/token",
    })
    firebase_admin.initialize_app(cred, {
        "storageBucket": f'{os.getenv("FIREBASE_PROJECT_ID")}.appspot.com'
    })

# Export these — import them in main.py
db  = firestore.client()   # Firestore database
auth_client = auth         # Firebase Auth Admin
bucket = storage.bucket()  # Firebase Storage
