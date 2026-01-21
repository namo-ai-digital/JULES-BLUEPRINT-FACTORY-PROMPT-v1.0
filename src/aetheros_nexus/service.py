from typing import List, Optional, Dict, Tuple, Any
from datetime import datetime
import math

from .models import Memory, PsycheEvolution, OverlappingMemories
from .repository import MemoryRepository
from .utils import generate_cosmic_signature, calculate_resonance, PHI

class NexusService:
    def __init__(self, repository: MemoryRepository):
        self.repo = repository

    def create_memory(self, memory: Memory) -> str:
        """
        Creates a new memory in the Nexus.
        Calculates cosmic signature, growth vectors, and handles overlapping links.
        """
        # 1. Generate Cosmic Signature
        sig_data = [
            memory.event.description,
            ",".join(map(str, memory.emotion.spectrum.values())),
            f"{memory.psyche_evolution.pre_state}-{memory.psyche_evolution.post_state}"
        ]
        memory.cosmic_signature = generate_cosmic_signature(sig_data)

        # 2. Calculate Growth Vector (Psyche Evolution)
        if not memory.psyche_evolution.growth_vector:
            spectrum = memory.emotion.spectrum
            vec = [
                spectrum.get('joy', 0.0) * PHI,
                spectrum.get('sorrow', 0.0) * -1.0,
                spectrum.get('rage', 0.0) * 0.5,
                spectrum.get('serenity', 0.0) * PHI * PHI
            ]
            memory.psyche_evolution.growth_vector = vec

        # 3. Calculate Resonance
        if memory.emotion.resonance == 0.0:
            memory.emotion.resonance = calculate_resonance(memory.emotion.spectrum)

        # 4. Find Related Memories
        related_memories = self.repo.find_similar_by_spectrum(memory.emotion.spectrum, limit=5)

        overlap_ids = []
        batch_updates: List[Tuple[str, Dict[str, Any]]] = []

        for related in related_memories:
            if related.id == memory.id:
                continue

            overlap_ids.append(related.id)

            # Reciprocal update (Update the related memory to point to this new one)
            current_ids = related.overlapping_memories.memory_ids
            if memory.id not in current_ids:
                new_ids = current_ids + [memory.id]
                new_count = len(new_ids)
                new_coeff = 1.0 - (1.0 / (new_count * PHI + 1))

                # Prepare partial update
                update_data = {
                    'overlapping_memories.memory_ids': new_ids,
                    'overlapping_memories.fusion_coefficient': new_coeff
                }
                batch_updates.append((related.id, update_data))

        # Update the new memory object
        memory.overlapping_memories.memory_ids = overlap_ids
        count = len(overlap_ids)
        memory.overlapping_memories.fusion_coefficient = 1.0 - (1.0 / (count * PHI + 1))

        # 5. Save the new memory
        # We save this first to ensure it exists
        self.repo.save(memory)

        # 6. Execute Batch Update for related memories
        if batch_updates:
            self.repo.batch_update(batch_updates)

        return memory.id

    def recall_memory(self, query: str, emotion_filter: Optional[str] = None) -> List[Memory]:
        """
        Recalls memories based on a query and optional emotion filter.
        """
        candidates = self.repo.list_all(limit=100, order_by='importance')

        # Filter by text match
        results = []
        query_lower = query.lower()
        for mem in candidates:
            if query_lower in mem.event.description.lower():
                results.append(mem)

        if not results:
            results = candidates[:10]

        if emotion_filter:
            results = [
                m for m in results
                if m.emotion.spectrum.get(emotion_filter, 0.0) > 0.7
            ]

        # Update Evolution Stats
        batch_updates: List[Tuple[str, Dict[str, Any]]] = []

        for mem in results:
            mem.recall_count += 1
            mem.last_recalled = datetime.utcnow() # Note: kept utcnow for compatibility, ignored warning

            boost = (mem.emotion.resonance * math.log(mem.recall_count + 1)) / 10.0
            new_importance = min(mem.importance + boost, 100.0)
            mem.importance = new_importance

            # Prepare update
            update_data = {
                'recall_count': mem.recall_count,
                'last_recalled': mem.last_recalled,
                'importance': new_importance
            }
            batch_updates.append((mem.id, update_data))

        if batch_updates:
            self.repo.batch_update(batch_updates)

        return results

    def delete_memory(self, memory_id: str) -> None:
        """
        Deletes a memory and removes references to it from overlapping memories.
        """
        target = self.repo.get(memory_id)
        if not target:
            return

        batch_updates: List[Tuple[str, Dict[str, Any]]] = []

        # Find neighbors using the data in the target
        # Limitation: If the graph is not consistent, we might miss some inbound links
        # unless we query all memories (expensive). We rely on the stored adjacency list.
        for neighbor_id in target.overlapping_memories.memory_ids:
            neighbor = self.repo.get(neighbor_id)
            if neighbor and memory_id in neighbor.overlapping_memories.memory_ids:
                current_ids = neighbor.overlapping_memories.memory_ids
                new_ids = [nid for nid in current_ids if nid != memory_id]

                update_data = {
                    'overlapping_memories.memory_ids': new_ids
                }
                batch_updates.append((neighbor.id, update_data))

        if batch_updates:
            self.repo.batch_update(batch_updates)

        self.repo.delete(memory_id)

    def list_memories(self, order_by: str = 'importance', limit: int = 10) -> List[Memory]:
        return self.repo.list_all(limit=limit, order_by=order_by)
