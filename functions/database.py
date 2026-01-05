import firebase_admin
from firebase_admin import firestore, initialize_app

# Solo inicializa si no hay aplicaciones activas
if not firebase_admin._apps:
    initialize_app()

db = firestore.client()

def get_db():
    return db