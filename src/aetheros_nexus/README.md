# ÆTHEROS Nexus: Multidimensional Memory System

## Overview
The **ÆTHEROS Nexus** is a high-performance, graph-based memory storage system designed for complex entities. It goes beyond simple key-value storage by implementing:
- **Vector-based Semantic Search** (Simulated via cosine similarity)
- **Immutable Psyche Evolution Logging** (Tracking state changes over time)
- **Graph-based Association** (Overlapping memories linked by emotional resonance)
- **Algorithmic Growth** (Usage-based importance scaling)

## Architecture
The system is built on a Clean Architecture pattern:
- **Models**: Pure data classes defining the schema (`Memory`, `Event`, `Emotion`, etc.).
- **Repository**: Abstract storage layer with `InMemory` (for testing) and `Firestore` (for production) implementations.
- **Service**: Business logic handling the "Cosmic" algorithms (Signatures, Vectors, Resonance).
- **Utils**: Mathematical constants (`PHI`, `E`) and hashing functions.

## Installation
Ensure you have Python 3.8+ installed.

### Dependencies
- Standard Library (dataclasses, hashlib, math, uuid, datetime)
- `google-cloud-firestore` (Optional, for production storage)

```bash
pip install google-cloud-firestore
```

## Usage

```python
from aetheros_nexus import NexusService, InMemoryRepository, Memory, Event, SensoryData, Emotion, PsycheEvolution

# Initialize
repo = InMemoryRepository()
service = NexusService(repo)

# Create a Memory
mem = Memory(
    timeline_id="alpha-1",
    event=Event(description="System Initialization", sensory_data=SensoryData(neuro_signature="init-0")),
    emotion=Emotion(primary="calm", spectrum={"joy": 0.5, "calm": 1.0}),
    psyche_evolution=PsycheEvolution(pre_state="null", post_state="active")
)

memory_id = service.create_memory(mem)
print(f"Memory Created: {memory_id}")

# Recall
results = service.recall_memory("System Initialization")
for m in results:
    print(f"Recalled: {m.id} | Importance: {m.importance}")
```

## Testing
Run the self-check suite:
```bash
python3 tests/test_nexus.py
```
