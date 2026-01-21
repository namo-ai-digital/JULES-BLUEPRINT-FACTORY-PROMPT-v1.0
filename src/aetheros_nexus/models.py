from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional
from datetime import datetime
import uuid

@dataclass
class SensoryData:
    neuro_signature: str
    images: List[str] = field(default_factory=list)
    sounds: List[str] = field(default_factory=list)

@dataclass
class Event:
    description: str
    sensory_data: SensoryData

@dataclass
class Emotion:
    primary: str
    spectrum: Dict[str, float]  # e.g., {'joy': 0.8, 'sorrow': 0.1}
    resonance: float = 0.0

@dataclass
class RelationalEntity:
    id: str
    bond_delta: float  # -1.0 to 1.0

@dataclass
class RelationalShift:
    entities: List[RelationalEntity] = field(default_factory=list)
    cosmic_impact: float = 0.0  # 0-10

@dataclass
class PsycheEvolution:
    pre_state: str
    post_state: str
    growth_vector: List[float] = field(default_factory=list)

@dataclass
class OverlappingMemories:
    memory_ids: List[str] = field(default_factory=list)
    fusion_coefficient: float = 0.0  # 0-1

@dataclass
class Memory:
    # Core Identity
    timeline_id: str
    event: Event
    emotion: Emotion
    psyche_evolution: PsycheEvolution

    # Optional / Auto-generated
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    relational_shift: RelationalShift = field(default_factory=RelationalShift)
    overlapping_memories: OverlappingMemories = field(default_factory=OverlappingMemories)

    # Metadata
    timestamp: datetime = field(default_factory=datetime.utcnow)
    alternate_timestamps: Dict[str, datetime] = field(default_factory=dict)

    # Evolution Metrics
    importance: float = 50.0  # 0-100
    recall_count: int = 0
    last_recalled: Optional[datetime] = None
    cosmic_signature: str = ""

    def to_dict(self) -> Dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: Dict) -> 'Memory':
        # Helper to reconstruct nested objects from a dictionary
        # This acts as a rudimentary serialization layer

        # Reconstruct SensoryData
        sensory_data_raw = data['event'].get('sensory_data', {})
        sensory = SensoryData(**sensory_data_raw)
        event = Event(description=data['event']['description'], sensory_data=sensory)

        # Reconstruct Emotion
        emotion = Emotion(**data['emotion'])

        # Reconstruct RelationalShift
        rel_entities = [RelationalEntity(**e) for e in data.get('relational_shift', {}).get('entities', [])]
        rel_shift = RelationalShift(
            entities=rel_entities,
            cosmic_impact=data.get('relational_shift', {}).get('cosmic_impact', 0.0)
        )

        # Reconstruct PsycheEvolution
        psyche = PsycheEvolution(**data['psyche_evolution'])

        # Reconstruct OverlappingMemories
        overlap = OverlappingMemories(**data.get('overlapping_memories', {}))

        # Handle Timestamps
        ts = data.get('timestamp')
        if isinstance(ts, str):
            ts = datetime.fromisoformat(ts)
        elif isinstance(ts, (int, float)):
             ts = datetime.fromtimestamp(ts)

        last_recalled = data.get('last_recalled')
        if last_recalled:
            if isinstance(last_recalled, str):
                last_recalled = datetime.fromisoformat(last_recalled)
            elif isinstance(last_recalled, (int, float)):
                last_recalled = datetime.fromtimestamp(last_recalled)

        return Memory(
            id=data.get('id'),
            timeline_id=data['timeline_id'],
            event=event,
            emotion=emotion,
            psyche_evolution=psyche,
            relational_shift=rel_shift,
            overlapping_memories=overlap,
            timestamp=ts,
            alternate_timestamps=data.get('alternate_timestamps', {}),
            importance=data.get('importance', 50.0),
            recall_count=data.get('recall_count', 0),
            last_recalled=last_recalled,
            cosmic_signature=data.get('cosmic_signature', "")
        )
