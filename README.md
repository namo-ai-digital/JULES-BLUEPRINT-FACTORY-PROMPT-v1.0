# Infinity Evolution Memory System

A Firestore-based memory storage system designed for self-evolving AI applications. This module implements the "Infinity Evolution" concept, where the system learns and reinforces memory importance through interaction, effectively becoming "smarter" with every usage.

## Features

*   **Self-Reinforcement**: Every memory recall updates the memory's importance and specific dimension weights based on relevancy.
*   **Dynamic Data Model**: Flexible `MemoryObject` structure supporting emotional tagging, relational shifts, and psyche evolution.
*   **Scheduled Tuning**: Mechanisms to normalize and evolve memory weights over time (e.g., via Cloud Functions).
*   **Overlapping Fusion**: (Architecture Support) Logic to handle referencing and fusion of overlapping memories.

## Installation

This module requires Python 3.7+ and the following dependencies:

```bash
pip install firebase-admin google-cloud-firestore
```

## Configuration

Ensure you have Google Cloud Firestore credentials configured. The system uses the default `firebase_admin` initialization or accepts an existing `firestore.Client` instance.

## Usage

### Initialization

```python
from infinity_evolution.core import InfinityMemorySystem

# Initialize with default credentials
memory_system = InfinityMemorySystem()
```

### Creating a Memory

```python
from infinity_evolution.models import MemoryObject
from datetime import datetime

memory = MemoryObject(
    event="User discussed quantum mechanics",
    emotion="curiosity",
    timestamp=datetime.now()
)

memory_id = memory_system.create_memory(memory)
print(f"Created memory: {memory_id}")
```

### Recalling Memories (Self-Learning)

Calling `recall_memory` automatically triggers the self-reinforcement mechanism, updating the `importance` and `usageCount` of retrieved memories.

```python
# Search for memories related to "quantum" with "curiosity" emotion
results = memory_system.recall_memory(query="quantum", emotion_filter="curiosity")

for res in results:
    print(f"ID: {res['id']}, Score: {res['score']}, Event: {res['event']}")
```

### Maintenance and Evolution

The `MemoryEvolution` class handles background tasks, such as daily tuning of global coefficients.

```python
from infinity_evolution.evolution import MemoryEvolution

evolution_mgr = MemoryEvolution(memory_system)

# Run this periodically (e.g., via Cloud Scheduler)
evolution_mgr.perform_scheduled_tuning()
```

## Data Structure

The system uses the `memories` collection in Firestore with the following schema:

| Field | Type | Description |
|-------|------|-------------|
| `event` | String | Description of the event. |
| `emotion` | String | Emotional tag (e.g., joy, sadness). |
| `relationalShift` | Array | Changes in relationships (e.g., `{with: "Alice", type: "ally"}`). |
| `psycheEvolution` | Array | Psychological insights/stages. |
| `dimensionWeights` | Map | Weights for different dimensions, updated via self-learning. |
| `importance` | Number | Learned importance score. |
| `usageCount` | Number | Frequency of recall. |

## Architecture Note

For production environments with large datasets, it is recommended to integrate a dedicated full-text search engine (e.g., Algolia, Elasticsearch) alongside Firestore, as the native full-text search capabilities are limited. The provided `recall_memory` implementation uses a hybrid approach suitable for moderate datasets or prototypes.
