from typing import List, Optional, Dict
from .models import NexusNode

class NexusRepository:
    def __init__(self):
        self._store: Dict[str, NexusNode] = {}

    def get(self, node_id: str) -> Optional[NexusNode]:
        return self._store.get(node_id)

    def save(self, node: NexusNode) -> None:
        self._store[node.node_id] = node

    def delete(self, node_id: str) -> None:
        if node_id in self._store:
            del self._store[node_id]

    def list_by_dimension(self, dimension: str) -> List[NexusNode]:
        return [n for n in self._store.values() if n.dimension == dimension]

    def batch_save(self, nodes: List[NexusNode]) -> None:
        """Atomic-like batch save."""
        # In a real DB, this would be a transaction
        for node in nodes:
            self._store[node.node_id] = node
