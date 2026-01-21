from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import datetime

@dataclass
class EmotionTrace:
    from_tag: str
    to_tag: str
    at: datetime

@dataclass
class PsycheEvolution:
    stage: str
    insight: str
    at: datetime

@dataclass
class MemoryObject:
    event: str
    timestamp: datetime
    id: Optional[str] = None
    emotion_tag: Optional[str] = None
    emotion_intensity: float = 0.0
    emotionshifttrace: List[EmotionTrace] = field(default_factory=list)
    relationalShift: List[Dict[str, Any]] = field(default_factory=list)
    psycheEvolution: List[PsycheEvolution] = field(default_factory=list)
    # Storing overlapping memories as IDs for simplicity in this abstraction
    overlappingMemory: List[str] = field(default_factory=list)
    importance: float = 0.0
    lastAccessed: Optional[datetime] = None
    dimensionWeights: Dict[str, float] = field(default_factory=lambda: {
        "emotion": 0.0,
        "event": 0.0,
        "relationalShift": 0.0
    })

    def to_dict(self) -> Dict[str, Any]:
        """Converts the memory object to a dictionary suitable for Firestore."""
        return {
            "event": self.event,
            "emotion_tag": self.emotion_tag,
            "emotion_intensity": self.emotion_intensity,
            "emotionshifttrace": [
                {"from": t.from_tag, "to": t.to_tag, "at": t.at}
                for t in self.emotionshifttrace
            ],
            "relationalShift": self.relationalShift,
            "psycheEvolution": [
                {"stage": p.stage, "insight": p.insight, "at": p.at}
                for p in self.psycheEvolution
            ],
            "overlappingMemory": self.overlappingMemory,
            "timestamp": self.timestamp,
            "importance": self.importance,
            "lastAccessed": self.lastAccessed,
            "dimensionWeights": self.dimensionWeights
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any], memory_id: Optional[str] = None) -> 'MemoryObject':
        """Creates a MemoryObject from a dictionary."""
        trace_data = data.get("emotionshifttrace", [])
        traces = [
            EmotionTrace(from_tag=t["from"], to_tag=t["to"], at=t["at"])
            for t in trace_data
        ]

        psyche_data = data.get("psycheEvolution", [])
        psyche_evo = [
            PsycheEvolution(stage=p["stage"], insight=p["insight"], at=p["at"])
            for p in psyche_data
        ]

        return cls(
            id=memory_id,
            event=data.get("event", ""),
            timestamp=data.get("timestamp", datetime.now()),
            emotion_tag=data.get("emotion_tag"),
            emotion_intensity=data.get("emotion_intensity", 0.0),
            emotionshifttrace=traces,
            relationalShift=data.get("relationalShift", []),
            psycheEvolution=psyche_evo,
            overlappingMemory=data.get("overlappingMemory", []),
            importance=data.get("importance", 0.0),
            lastAccessed=data.get("lastAccessed"),
            dimensionWeights=data.get("dimensionWeights", {})
        )
