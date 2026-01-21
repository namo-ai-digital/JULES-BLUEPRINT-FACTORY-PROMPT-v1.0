from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import uuid

@dataclass
class NexusNode:
    """
    Represents a node in the Aetheros Nexus multidimensional memory space.
    """
    node_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    dimension: str = "default"
    payload: Dict[str, Any] = field(default_factory=dict)
    links: List[str] = field(default_factory=list) # IDs of connected nodes
    weight: float = 1.0
