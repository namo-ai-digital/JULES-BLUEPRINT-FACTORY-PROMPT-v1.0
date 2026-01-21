from typing import List, Optional
from .models import MemoryObject
from .storage import MemoryStorage

class MemoryManager:
    def __init__(self, storage: Optional[MemoryStorage] = None):
        self.storage = storage or MemoryStorage()

    def store_memory(self, content: str, tags: List[str] = None) -> MemoryObject:
        """Creates and stores a new memory."""
        mem = MemoryObject(content=content, tags=tags or [])
        self.storage.save(mem)
        return mem

    def recall_memory(self, query: str) -> List[MemoryObject]:
        """
        Retrieves memories matching the query and applies self-reinforcement.
        """
        memories = self.storage.search(query)

        # Self-reinforcement: Retreived memories are "remembered" and thus strengthened.
        for mem in memories:
            mem.reinforce(1.0)
            self.storage.save(mem)

        # Sort by reinforcement score
        memories.sort(key=lambda x: x.reinforcement_score, reverse=True)
        return memories
