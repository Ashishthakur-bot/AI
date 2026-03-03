from typing import Any, Dict

try:
    import firebase_admin
    from firebase_admin import credentials, db

    try:
        cred = credentials.Certificate("firebase.json")
        firebase_admin.initialize_app(cred, {"databaseURL": "YOUR_DB_URL"})
        _CLOUD_ENABLED = True
    except FileNotFoundError:
        # firebase.json not present – disable cloud sync gracefully
        _CLOUD_ENABLED = False
except ImportError:
    # firebase_admin not installed – disable cloud sync gracefully
    _CLOUD_ENABLED = False


def sync_memory(user: str, data: Dict[str, Any]) -> None:
    """
    Sync memory to Firebase if configured; otherwise do nothing.
    """
    if not _CLOUD_ENABLED:
        return

    ref = db.reference(f"users/{user}")
    ref.set(data)
