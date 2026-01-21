from typing import List, Optional, Dict, Any
from datetime import datetime
import firebase_admin
from firebase_admin import firestore
from google.cloud import firestore as google_firestore
from .models import MemoryObject

class InfinityMemorySystem:
    def __init__(self, db: Optional[google_firestore.Client] = None):
        """
        Initialize the Infinity Memory System.

        Args:
            db: Optional Firestore client. If not provided, initializes a new one
                using firebase_admin.firestore.client().
        """
        if db:
            self.db = db
        else:
            try:
                if not firebase_admin._apps:
                    firebase_admin.initialize_app()
                self.db = firestore.client()
            except Exception as e:
                # Fallback for testing or if environment not fully set up
                print(f"Warning: Could not initialize Firestore client: {e}")
                self.db = None

        if self.db:
            self.collection = self.db.collection('memories')
        else:
            self.collection = None

    def create_memory(self, memory: MemoryObject) -> str:
        """
        Create a new memory in the system.
        """
        if not self.collection:
            raise RuntimeError("Firestore client not initialized")

        now = datetime.now()

        # Set defaults if not present
        if not memory.timestamp:
            memory.timestamp = now

        # Base weights as per specification
        memory.dimension_weights = {
            "event": 1.0,
            "emotion": 1.0,
            "relationalShift": 1.0,
            "psycheEvolution": 1.0
        }

        memory.importance = 1.0
        memory.usage_count = 0
        memory.last_accessed = None

        doc_ref = self.collection.add(memory.to_dict())
        return doc_ref[1].id

    def recall_memory(self, query: str, emotion_filter: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Recall memories based on query and emotion.
        Implements self-learning updates on recalled memories.
        """
        if not self.collection:
            raise RuntimeError("Firestore client not initialized")

        # 1. Search Strategy
        # Note: In a full production system, this should use a full-text search engine (Algolia/Elastic).
        # Here we follow the blueprint: query by importance, filter by emotion, limit 20.
        query_ref = self.collection.order_by('importance', direction=google_firestore.Query.DESCENDING).limit(20)

        if emotion_filter:
            query_ref = query_ref.where(field_path='emotion', op_string='==', value=emotion_filter)

        docs = query_ref.stream()
        results = []

        # Batch for updates
        batch = self.db.batch()
        updates_count = 0

        for doc in docs:
            data = doc.to_dict()
            m_obj = MemoryObject.from_dict(data)

            # 2. Calculate Relevancy
            # Simple containment check as per blueprint
            text_score = 1.0 if query in m_obj.event else 0.0

            # Use dot notation for nested map access in Firestore
            # m_obj.dimension_weights is a dict
            emotion_weight = m_obj.dimension_weights.get("emotion", 0.0)
            emotion_score = emotion_weight if emotion_filter else 0.0

            final_score = text_score + emotion_score

            # Add to results
            result_item = data.copy()
            result_item['id'] = doc.id
            result_item['score'] = final_score
            results.append(result_item)

            # 3. Self-Learning Update
            # Update usage and importance
            new_importance = m_obj.importance + (0.1 * final_score)
            new_usage_count = m_obj.usage_count + 1
            new_emotion_weight = emotion_weight + 0.05

            update_data = {
                'usageCount': new_usage_count,
                'lastAccessed': datetime.now(),
                'importance': new_importance,
                'dimensionWeights.emotion': new_emotion_weight
            }

            batch.update(doc.reference, update_data)
            updates_count += 1

        if updates_count > 0:
            batch.commit()

        # 4. Return results sorted by score
        return sorted(results, key=lambda x: x['score'], reverse=True)

    def delete_memory(self, memory_id: str):
        """
        Delete a memory and update references in overlapping memories.
        """
        if not self.collection:
            raise RuntimeError("Firestore client not initialized")

        ref = self.collection.document(memory_id)

        # Find related memories that reference this one
        # 'overlappingMemory' is an array of strings (IDs or paths) or References.
        # The blueprint uses DocumentReference in TypeScript.
        # In Python/Firestore structure, if we stored them as strings or references, we query accordingly.
        # Assuming we stored IDs or Paths as per our Model implementation (List[str]).

        # We need to query where array contains this ID.
        # If we stored actual References, we would query by reference.
        # Our model `MemoryObject` uses `overlapping_memory: List[str]`.
        # So we query for the ID.

        related_query = self.collection.where(field_path='overlappingMemory', op_string='array_contains', value=memory_id)
        related_docs = related_query.stream()

        batch = self.db.batch()

        # Update related docs to remove the reference
        for doc in related_docs:
            data = doc.to_dict()
            refs = data.get('overlappingMemory', [])
            if memory_id in refs:
                # Firestore array_remove is cleaner if just removing an element
                batch.update(doc.reference, {
                    'overlappingMemory': google_firestore.ArrayRemove([memory_id])
                })

        # Delete the target document
        batch.delete(ref)
        batch.commit()

    def list_memories(self, order_by: str = 'importance') -> List[Dict[str, Any]]:
        """
        List memories sorted by a specific field.
        Valid order_by: 'emotion', 'importance', 'timestamp'
        """
        if not self.collection:
            raise RuntimeError("Firestore client not initialized")

        query_ref = self.collection

        if order_by == 'emotion':
            # Ordering by nested field dimensionWeights.emotion
            query_ref = query_ref.order_by('dimensionWeights.emotion', direction=google_firestore.Query.DESCENDING)
        elif order_by in ['importance', 'timestamp']:
            query_ref = query_ref.order_by(order_by, direction=google_firestore.Query.DESCENDING)
        else:
            # Default fallback
            query_ref = query_ref.order_by('importance', direction=google_firestore.Query.DESCENDING)

        docs = query_ref.limit(50).stream()
        return [{'id': doc.id, **doc.to_dict()} for doc in docs]
