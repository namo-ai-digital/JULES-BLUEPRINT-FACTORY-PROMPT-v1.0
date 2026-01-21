from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any, Tuple
from .models import Memory
from .utils import vector_similarity

class MemoryRepository(ABC):
    @abstractmethod
    def save(self, memory: Memory, merge: bool = False) -> str:
        """Saves a memory. If merge is True, updates existing fields."""
        pass

    @abstractmethod
    def get(self, memory_id: str) -> Optional[Memory]:
        pass

    @abstractmethod
    def delete(self, memory_id: str) -> None:
        pass

    @abstractmethod
    def update(self, memory_id: str, updates: Dict[str, Any]) -> None:
        """Performs a partial update on a memory."""
        pass

    @abstractmethod
    def batch_update(self, updates: List[Tuple[str, Dict[str, Any]]]) -> None:
        """Performs multiple partial updates atomically if possible."""
        pass

    @abstractmethod
    def list_all(self, limit: int = 100, order_by: str = 'timestamp') -> List[Memory]:
        pass

    @abstractmethod
    def find_similar_by_spectrum(self, spectrum: Dict[str, float], limit: int = 5) -> List[Memory]:
        pass

class InMemoryRepository(MemoryRepository):
    def __init__(self):
        self._storage: Dict[str, Memory] = {}

    def save(self, memory: Memory, merge: bool = False) -> str:
        # In-memory 'merge' is complex with nested objects without a deep merge util.
        # For simplicity in this mock, if merge is True, we assume the object
        # passed IS the merged state (handled by service) or we just overwrite.
        # But to be correct to the interface:
        self._storage[memory.id] = memory
        return memory.id

    def update(self, memory_id: str, updates: Dict[str, Any]) -> None:
        if memory_id in self._storage:
            # This is a shallow update simulation.
            # In a real app, dot notation "overlapping.ids" needs parsing.
            # We will rely on the service to pass full objects to 'save'
            # OR use this update only for top-level simple fields if possible.
            # HOWEVER, for the sake of the 'batch' requirement, we often update nested.
            # Let's try to handle basic dot notation manually.
            mem = self._storage[memory_id]
            # Convert to dict, update, convert back
            data = mem.to_dict()

            for key, value in updates.items():
                # Handle simple dot notation for 1 level deep (e.g. overlapping_memories.memory_ids)
                if '.' in key:
                    parts = key.split('.')
                    current = data
                    for part in parts[:-1]:
                        if part not in current:
                            current[part] = {}
                        current = current[part]
                    current[parts[-1]] = value
                else:
                    data[key] = value

            self._storage[memory_id] = Memory.from_dict(data)

    def batch_update(self, updates: List[Tuple[str, Dict[str, Any]]]) -> None:
        for mem_id, update_dict in updates:
            self.update(mem_id, update_dict)

    def get(self, memory_id: str) -> Optional[Memory]:
        return self._storage.get(memory_id)

    def delete(self, memory_id: str) -> None:
        if memory_id in self._storage:
            del self._storage[memory_id]

    def list_all(self, limit: int = 100, order_by: str = 'timestamp') -> List[Memory]:
        memories = list(self._storage.values())

        if order_by == 'timestamp':
            memories.sort(key=lambda x: x.timestamp, reverse=True)
        elif order_by == 'importance':
            memories.sort(key=lambda x: x.importance, reverse=True)
        elif order_by == 'resonance':
             memories.sort(key=lambda x: x.emotion.resonance, reverse=True)

        return memories[:limit]

    def find_similar_by_spectrum(self, spectrum: Dict[str, float], limit: int = 5) -> List[Memory]:
        all_keys = sorted(list(spectrum.keys()))
        target_vec = [spectrum.get(k, 0.0) for k in all_keys]

        candidates = []
        for mem in self._storage.values():
            mem_vec = [mem.emotion.spectrum.get(k, 0.0) for k in all_keys]
            similarity = vector_similarity(target_vec, mem_vec)
            candidates.append((similarity, mem))

        candidates.sort(key=lambda x: x[0], reverse=True)
        return [c[1] for c in candidates[:limit]]


class FirestoreRepository(MemoryRepository):
    def __init__(self, collection_name: str = 'memories', client=None):
        if client:
            self.db = client
        else:
            try:
                from google.cloud import firestore
                self.db = firestore.Client()
            except ImportError:
                raise ImportError("google-cloud-firestore is required for FirestoreRepository")

        self.collection = self.db.collection(collection_name)

    def save(self, memory: Memory, merge: bool = False) -> str:
        doc_ref = self.collection.document(memory.id)
        doc_ref.set(memory.to_dict(), merge=merge)
        return memory.id

    def update(self, memory_id: str, updates: Dict[str, Any]) -> None:
        self.collection.document(memory_id).update(updates)

    def batch_update(self, updates: List[Tuple[str, Dict[str, Any]]]) -> None:
        batch = self.db.batch()
        for mem_id, update_dict in updates:
            ref = self.collection.document(mem_id)
            batch.update(ref, update_dict)
        batch.commit()

    def get(self, memory_id: str) -> Optional[Memory]:
        doc = self.collection.document(memory_id).get()
        if doc.exists:
            return Memory.from_dict(doc.to_dict())
        return None

    def delete(self, memory_id: str) -> None:
        self.collection.document(memory_id).delete()

    def list_all(self, limit: int = 100, order_by: str = 'timestamp') -> List[Memory]:
        sort_field = order_by
        if order_by == 'resonance':
            sort_field = 'emotion.resonance'

        query = self.collection.order_by(
            sort_field,
            direction='DESCENDING'
        ).limit(limit)

        docs = query.stream()
        return [Memory.from_dict(doc.to_dict()) for doc in docs]

    def find_similar_by_spectrum(self, spectrum: Dict[str, float], limit: int = 5) -> List[Memory]:
        candidates = self.list_all(limit=100, order_by='importance')
        all_keys = sorted(list(spectrum.keys()))
        target_vec = [spectrum.get(k, 0.0) for k in all_keys]

        scored_candidates = []
        for mem in candidates:
            mem_vec = [mem.emotion.spectrum.get(k, 0.0) for k in all_keys]
            similarity = vector_similarity(target_vec, mem_vec)
            scored_candidates.append((similarity, mem))

        scored_candidates.sort(key=lambda x: x[0], reverse=True)
        return [c[1] for c in scored_candidates[:limit]]
