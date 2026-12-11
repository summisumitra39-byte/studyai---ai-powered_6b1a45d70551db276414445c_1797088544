import os
import firebase_admin
from firebase_admin import credentials, firestore

db = None

def init_firebase():
    global db
    if not firebase_admin._apps:
        cred = credentials.Certificate(os.getenv("FIREBASE_CREDENTIALS_PATH"))
        firebase_admin.initialize_app(cred)
    db = firestore.client()
    return db

def get_db():
    global db
    if db is None:
        db = init_firebase()
    return db

def save_data(collection, data):
    db = get_db()
    doc_ref = db.collection(collection).document()
    doc_ref.set(data)
    return doc_ref.id