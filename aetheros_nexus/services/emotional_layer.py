from typing import List, Optional, Any, Dict
from datetime import datetime
try:
    from google.cloud import firestore
except ImportError:
    firestore = None

from aetheros_nexus.repository.firestore import get_firestore_client
from aetheros_nexus.services.ai_service import AIService
from aetheros_nexus.models.memory import MemoryObject, EmotionTrace, PsycheEvolution

# Initialize AI Service
ai_service = AIService()

def auto_tag_emotion(memory_id: str) -> None:
    """
    Scans the memory event, analyzes sentiment using Vertex AI, and updates the emotion fields.
    If the emotion changes, it records the shift in the trace.
    """
    db = get_firestore_client()
    ref = db.collection('memories').document(memory_id)
    doc = ref.get()

    if not doc.exists:
        return

    data = doc.to_dict()
    memory = MemoryObject.from_dict(data, memory_id=doc.id)

    prev_tag = memory.emotion_tag

    # Analyze sentiment (Synchronous)
    tag, score = ai_service.analyze_sentiment(memory.event)

    updates: Dict[str, Any] = {
        "emotion_tag": tag,
        "emotion_intensity": score
    }

    now = datetime.now()

    # Check for shift
    if prev_tag and prev_tag != tag:
        new_trace = {
            "from": prev_tag,
            "to": tag,
            "at": now
        }
        current_trace = data.get("emotionshifttrace", [])
        current_trace.append(new_trace)
        updates["emotionshifttrace"] = current_trace

    ref.update(updates)

def recall_emotional_memory(
    query: str,
    filter_tag: Optional[str] = None,
    min_intensity: float = 0.0
) -> List[Dict[str, Any]]:
    """
    Retrieves memories based on emotional intensity and optional tag.
    Performs a simple text relevance check and updates memory importance (self-learning).
    """
    db = get_firestore_client()
    coll = db.collection('memories')

    # Build Query
    q = coll.where('emotion_intensity', '>=', min_intensity)

    if filter_tag:
        q = q.where('emotion_tag', '==', filter_tag)

    q = q.order_by('emotion_intensity', direction='DESCENDING').limit(30)

    docs = q.stream()

    results = []

    for doc in docs:
        data = doc.to_dict()
        memory_id = doc.id

        # Calculate scores
        event_text = data.get('event', '')
        text_score = 1.0 if query.lower() in event_text.lower() else 0.0
        intensity = data.get('emotion_intensity', 0.0)

        final_score = intensity + text_score

        # Result object
        result_item = data.copy()
        result_item['id'] = memory_id
        result_item['score'] = final_score
        results.append(result_item)

        # Self-learning: Update importance and weights
        current_importance = data.get('importance', 0.0)
        current_weights = data.get('dimensionWeights', {})
        current_emotion_weight = current_weights.get('emotion', 0.0)

        new_importance = current_importance + (0.2 * final_score)
        new_emotion_weight = current_emotion_weight + 0.1

        update_payload = {
            "lastAccessed": datetime.now(),
            "importance": new_importance,
            "dimensionWeights.emotion": new_emotion_weight
        }

        doc.reference.update(update_payload)

    results.sort(key=lambda x: x['score'], reverse=True)
    return results

def reflect_emotion(memory_id: str) -> Optional[str]:
    """
    Generates a meta-reflection for a memory and stores it in psycheEvolution.
    """
    db = get_firestore_client()
    ref = db.collection('memories').document(memory_id)
    doc = ref.get()

    if not doc.exists:
        return None

    data = doc.to_dict()
    event = data.get('event', '')
    emotion_tag = data.get('emotion_tag', '')

    # Get insight from AI
    insight = ai_service.analyze_emotion_reflection(event, emotion_tag)

    # Create new evolution entry
    new_evolution = {
        "stage": "reflection",
        "insight": insight,
        "at": datetime.now()
    }

    current_evolution = data.get('psycheEvolution', [])
    current_evolution.append(new_evolution)

    ref.update({
        "psycheEvolution": current_evolution
    })

    return insight
