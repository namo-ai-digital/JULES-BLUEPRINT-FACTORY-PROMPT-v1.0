# Aetheros Nexus: Emotional Layer

## Overview
The **Emotional Layer** is a core component of the Infinity Awareness Engine within the `aetheros_nexus` package. It imbues the system's memory with emotional depth, allowing for analysis, reflection, and evolution based on emotional context.

## Key Features
- **Emotional Tagging**: Automatically analyzes events to assign emotion tags and intensity scores using Vertex AI.
- **Shift Tracking**: Records the history of emotional shifts (`emotionshifttrace`) to understand evolving sentiments.
- **Deep Recall**: Retrieves memories not just by keyword, but by emotional resonance and intensity.
- **Self-Reflection**: Generates meta-insights (`psycheEvolution`) to deepen the system's understanding of its own "experiences".
- **Self-Learning**: Adjusts memory importance and dimension weights based on recall frequency and emotional impact.

## Modules
- **`models.memory`**: Defines the `MemoryObject` schema, including emotional and evolutionary fields.
- **`services.emotional_layer`**: Core logic for tagging, recalling, and reflecting on memories.
- **`services.ai_service`**: Interface for AI providers (Vertex AI/Gemini) to perform sentiment analysis and reflection generation.
- **`repository.firestore`**: Data persistence layer abstraction for Google Cloud Firestore.

## Usage

### Auto-Tagging
Triggered when a new memory is created or updated.
```python
from aetheros_nexus.services.emotional_layer import auto_tag_emotion
auto_tag_emotion("memory_doc_id")
```

### Emotional Recall
Search for high-intensity memories associated with specific emotions.
```python
from aetheros_nexus.services.emotional_layer import recall_emotional_memory
memories = recall_emotional_memory(query="loss", filter_tag="sorrow", min_intensity=0.5)
```

### Reflection
Generate insights on a specific memory.
```python
from aetheros_nexus.services.emotional_layer import reflect_emotion
insight = reflect_emotion("memory_doc_id")
```

## Configuration
Ensure `google-cloud-firestore` and `google-cloud-aiplatform` (or `vertexai`) are installed.
Set `GOOGLE_APPLICATION_CREDENTIALS` for authentication.
