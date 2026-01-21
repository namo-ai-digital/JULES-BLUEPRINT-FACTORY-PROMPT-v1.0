import os
import sys
from typing import Optional, List, Dict, Any
from .models import MemoryObject

# Handle Firebase import optionally
try:
    import firebase_admin
    from firebase_admin import credentials, firestore
    FIREBASE_AVAILABLE = True
except ImportError:
    FIREBASE_AVAILABLE = False
    # Mocking for testing without firebase-admin installed or if import fails
    firestore = None

class MemoryStorage:
    def __init__(self, use_firestore: bool = False, collection_name: str = "memories"):
        self.use_firestore = use_firestore and FIREBASE_AVAILABLE
        self.collection_name = collection_name
        self._local_storage: Dict[str, MemoryObject] = {}
        self._db = None

        if self.use_firestore:
            self._initialize_firestore()

    def _initialize_firestore(self):
        if not firebase_admin._apps:
            # Assumes GOOGLE_APPLICATION_CREDENTIALS is set or default auth works
            # In a real scenario, we might pass a credential path
            cred = credentials.ApplicationDefault()
            firebase_admin.initialize_app(cred)
        self._db = firestore.client()

    def save(self, memory: MemoryObject) -> None:
        """Saves a memory object to storage."""
        if self.use_firestore:
            doc_ref = self._db.collection(self.collection_name).document(memory.memory_id)
            doc_ref.set({
                "content": memory.content,
                "created_at": memory.created_at,
                "reinforcement_score": memory.reinforcement_score,
                "tags": memory.tags,
                "metadata": memory.metadata,
                "vector": memory.vector
            })
        else:
            self._local_storage[memory.memory_id] = memory

    def get(self, memory_id: str) -> Optional[MemoryObject]:
        """Retrieves a memory object by ID."""
        if self.use_firestore:
            doc = self._db.collection(self.collection_name).document(memory_id).get()
            if doc.exists:
                data = doc.to_dict()
                return self._dict_to_memory(memory_id, data)
            return None
        else:
            return self._local_storage.get(memory_id)

    def search(self, query: str) -> List[MemoryObject]:
        """
        Simple keyword search.
        In a real system, this would be vector search or full-text search.
        """
        results = []
        if self.use_firestore:
            # Firestore simple equality matches or we'd need a separate search index (e.g. Algolia)
            # For this blueprint, we'll do a simple retrieval of recent items and filter in code (inefficient but works for small scale)
            docs = self._db.collection(self.collection_name).limit(100).stream()
            for doc in docs:
                data = doc.to_dict()
                if query.lower() in data.get("content", "").lower():
                    results.append(self._dict_to_memory(doc.id, data))
        else:
            for mem in self._local_storage.values():
                if query.lower() in mem.content.lower():
                    results.append(mem)
        return results

    def _dict_to_memory(self, mid: str, data: Dict[str, Any]) -> MemoryObject:
        mem = MemoryObject(
            content=data.get("content", ""),
            memory_id=mid,
            reinforcement_score=data.get("reinforcement_score", 0.0),
            tags=data.get("tags", []),
            metadata=data.get("metadata", {}),
            vector=data.get("vector")
        )
        if "created_at" in data:
            # Handle Firestore datetime or standard datetime
            mem.created_at = data["created_at"]
        return mem
