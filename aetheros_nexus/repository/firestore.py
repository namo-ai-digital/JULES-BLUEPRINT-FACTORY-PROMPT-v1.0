from typing import Optional
import sys

# Handling imports to allow the code to exist in an environment without firebase-admin
# For production, ensure firebase-admin is installed.
try:
    from firebase_admin import firestore, initialize_app, get_app, App
except ImportError:
    # Mocking for environments where the dependency is missing (like this sandbox)
    # This ensures the file can be imported without crashing, but calling functions will fail
    # or rely on the user mocking the module in sys.modules.
    firestore = None
    initialize_app = None
    get_app = None
    App = None

_db_client = None

def get_firestore_client():
    """
    Returns a singleton Firestore client.
    Initializes the Firebase app if not already initialized.
    """
    global _db_client

    if firestore is None:
        raise ImportError("firebase_admin module is not installed.")

    if _db_client is None:
        try:
            get_app()
        except ValueError:
            # Initialize with default credentials
            initialize_app()
        _db_client = firestore.client()

    return _db_client
