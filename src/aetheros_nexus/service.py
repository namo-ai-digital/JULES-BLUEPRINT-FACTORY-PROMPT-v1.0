from typing import List, Dict, Any
from .models import NexusNode
from .repository import NexusRepository

class NexusService:
    def __init__(self, repository: NexusRepository):
        self.repo = repository

    def create_node(self, dimension: str, payload: Dict[str, Any]) -> NexusNode:
        node = NexusNode(dimension=dimension, payload=payload)
        self.repo.save(node)
        return node

    def link_nodes(self, source_id: str, target_id: str) -> bool:
        """Links two nodes together unidirectionally."""
        source = self.repo.get(source_id)
        target = self.repo.get(target_id)
        if source and target:
            if target_id not in source.links:
                source.links.append(target_id)
                self.repo.save(source)
            return True
        return False

    def batch_update_links(self, updates: List[tuple[str, str]]) -> None:
        """
        Atomic batch update for linking multiple nodes.
        updates: list of (source_id, target_id) tuples.
        """
        nodes_to_save = {}

        # First pass: validiate and prepare
        for src_id, tgt_id in updates:
            # Check if we already loaded it in this transaction
            src = nodes_to_save.get(src_id) or self.repo.get(src_id)
            tgt = nodes_to_save.get(tgt_id) or self.repo.get(tgt_id)

            if src and tgt:
                if tgt_id not in src.links:
                    src.links.append(tgt_id)
                    nodes_to_save[src_id] = src

        # Second pass: commit
        self.repo.batch_save(list(nodes_to_save.values()))
