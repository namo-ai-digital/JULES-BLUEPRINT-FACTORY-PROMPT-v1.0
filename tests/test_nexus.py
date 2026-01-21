import sys
import os
import unittest
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from aetheros_nexus.models import Memory, Event, SensoryData, Emotion, PsycheEvolution
from aetheros_nexus.repository import InMemoryRepository
from aetheros_nexus.service import NexusService

class TestAetherosNexus(unittest.TestCase):
    def setUp(self):
        self.repo = InMemoryRepository()
        self.service = NexusService(self.repo)

    def test_create_and_recall_memory(self):
        # Create Data
        event = Event(
            description="Witnessing the birth of a star",
            sensory_data=SensoryData(neuro_signature="alpha-9", images=["img1.jpg"])
        )
        emotion = Emotion(
            primary="awe",
            spectrum={"joy": 0.8, "serenity": 0.9, "awe": 1.0}
        )
        psyche = PsycheEvolution(pre_state="dormant", post_state="awakened")

        mem = Memory(
            timeline_id="earth-616",
            event=event,
            emotion=emotion,
            psyche_evolution=psyche
        )

        # Action: Create
        mem_id = self.service.create_memory(mem)
        self.assertIsNotNone(mem_id)

        # Verify Cosmic Signature generation
        saved_mem = self.repo.get(mem_id)
        self.assertTrue(len(saved_mem.cosmic_signature) > 0)
        self.assertTrue(len(saved_mem.psyche_evolution.growth_vector) > 0)

        # Action: Recall
        results = self.service.recall_memory("birth of a star")
        self.assertTrue(len(results) >= 1)
        self.assertEqual(results[0].id, mem_id)

        # Verify Evolution (Recall Count)
        self.assertEqual(results[0].recall_count, 1)
        self.assertGreater(results[0].importance, 50.0)

    def test_overlapping_memories(self):
        # Memory 1
        m1 = Memory(
            timeline_id="T1",
            event=Event(description="Event 1", sensory_data=SensoryData(neuro_signature="n1")),
            emotion=Emotion(primary="joy", spectrum={"joy": 0.9}),
            psyche_evolution=PsycheEvolution(pre_state="A", post_state="B")
        )
        id1 = self.service.create_memory(m1)

        # Memory 2 (Similar Emotion)
        m2 = Memory(
            timeline_id="T1",
            event=Event(description="Event 2", sensory_data=SensoryData(neuro_signature="n2")),
            emotion=Emotion(primary="joy", spectrum={"joy": 0.85}), # Similar vector
            psyche_evolution=PsycheEvolution(pre_state="B", post_state="C")
        )
        id2 = self.service.create_memory(m2)

        # Verify Linkage
        m1_updated = self.repo.get(id1)
        m2_updated = self.repo.get(id2)

        # m2 should link to m1 because m1 existed and was similar
        self.assertIn(id1, m2_updated.overlapping_memories.memory_ids)

        # m1 should have been updated to link to m2 (reciprocal)
        self.assertIn(id2, m1_updated.overlapping_memories.memory_ids)

    def test_delete_memory(self):
        # Create two linked memories
        m1 = Memory(
            timeline_id="T1",
            event=Event(description="D1", sensory_data=SensoryData(neuro_signature="n")),
            emotion=Emotion(primary="x", spectrum={"x": 1.0}),
            psyche_evolution=PsycheEvolution(pre_state="a", post_state="b")
        )
        id1 = self.service.create_memory(m1)

        m2 = Memory(
            timeline_id="T1",
            event=Event(description="D2", sensory_data=SensoryData(neuro_signature="n")),
            emotion=Emotion(primary="x", spectrum={"x": 0.9}),
            psyche_evolution=PsycheEvolution(pre_state="a", post_state="b")
        )
        id2 = self.service.create_memory(m2)

        # Verify link exists
        self.assertIn(id1, self.repo.get(id2).overlapping_memories.memory_ids)

        # Delete m1
        self.service.delete_memory(id1)

        # Verify m1 is gone
        self.assertIsNone(self.repo.get(id1))

        # Verify m2 no longer links to m1
        m2_updated = self.repo.get(id2)
        self.assertNotIn(id1, m2_updated.overlapping_memories.memory_ids)

if __name__ == '__main__':
    unittest.main()
