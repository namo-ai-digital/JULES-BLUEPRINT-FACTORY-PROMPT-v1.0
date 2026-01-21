from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime, timezone
import uuid

@dataclass
class MemoryObject:
    """
    Represents a unit of memory within the Infinite Evolution system.
    """
    content: str
    memory_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    reinforcement_score: float = 0.0
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    # Vector embedding for semantic search (placeholder for actual vector)
    vector: Optional[List[float]] = None

    def reinforce(self, value: float = 1.0) -> None:
        """Increases the reinforcement score of the memory."""
        self.reinforcement_score += value

    def decay(self, value: float = 0.1) -> None:
        """Decreases the reinforcement score (forgetting mechanism)."""
        self.reinforcement_score = max(0.0, self.reinforcement_score - value)
