from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime

@dataclass
class RelationalShift:
    with_entity: str
    type: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "with": self.with_entity,
            "type": self.type
        }

@dataclass
class PsycheEvolution:
    stage: str
    insight: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "stage": self.stage,
            "insight": self.insight
        }

@dataclass
class MemoryObject:
    event: str
    emotion: str
    relational_shift: List[RelationalShift] = field(default_factory=list)
    psyche_evolution: List[PsycheEvolution] = field(default_factory=list)
    overlapping_memory: List[str] = field(default_factory=list)  # Storing IDs or Paths

    # System managed fields
    timestamp: Optional[datetime] = None
    importance: float = 0.0
    usage_count: int = 0
    last_accessed: Optional[datetime] = None
    dimension_weights: Dict[str, float] = field(default_factory=lambda: {
        "event": 1.0,
        "emotion": 1.0,
        "relationalShift": 1.0,
        "psycheEvolution": 1.0
    })

    def to_dict(self) -> Dict[str, Any]:
        return {
            "event": self.event,
            "emotion": self.emotion,
            "relationalShift": [r.to_dict() for r in self.relational_shift],
            "psycheEvolution": [p.to_dict() for p in self.psyche_evolution],
            "overlappingMemory": self.overlapping_memory,
            "timestamp": self.timestamp,
            "importance": self.importance,
            "usageCount": self.usage_count,
            "lastAccessed": self.last_accessed,
            "dimensionWeights": self.dimension_weights
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MemoryObject':
        # Handle relational_shift
        rel_shifts = []
        if "relationalShift" in data:
            for r in data["relationalShift"]:
                rel_shifts.append(RelationalShift(with_entity=r.get("with", ""), type=r.get("type", "")))

        # Handle psyche_evolution
        psyche_evos = []
        if "psycheEvolution" in data:
            for p in data["psycheEvolution"]:
                psyche_evos.append(PsycheEvolution(stage=p.get("stage", ""), insight=p.get("insight", "")))

        return cls(
            event=data.get("event", ""),
            emotion=data.get("emotion", ""),
            relational_shift=rel_shifts,
            psyche_evolution=psyche_evos,
            overlapping_memory=data.get("overlappingMemory", []),
            timestamp=data.get("timestamp"),
            importance=data.get("importance", 0.0),
            usage_count=data.get("usageCount", 0),
            last_accessed=data.get("lastAccessed"),
            dimension_weights=data.get("dimensionWeights", {
                "event": 1.0,
                "emotion": 1.0,
                "relationalShift": 1.0,
                "psycheEvolution": 1.0
            })
        )
