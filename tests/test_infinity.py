import pytest
import sys
from unittest.mock import MagicMock

# Mock firebase_admin before importing infinity_evolution.storage
sys.modules['firebase_admin'] = MagicMock()
sys.modules['firebase_admin.credentials'] = MagicMock()
sys.modules['firebase_admin.firestore'] = MagicMock()

from infinity_evolution import MemoryManager, MemoryObject

def test_memory_storage_and_recall():
    # Use local storage by default if firebase mock logic handles it,
    # but our code checks ImportError or FIREBASE_AVAILABLE flag.
    # Since we mocked it, it might try to use it.
    # However, our MemoryStorage defaults to use_firestore=False.

    manager = MemoryManager()

    # Store
    mem = manager.store_memory("Test memory content", tags=["test"])
    assert mem.content == "Test memory content"
    assert "test" in mem.tags

    # Recall
    results = manager.recall_memory("Test")
    assert len(results) >= 1
    assert results[0].content == "Test memory content"

    # Reinforcement check
    # recall_memory triggers reinforcement
    assert results[0].reinforcement_score > 0.0

def test_memory_object_decay():
    mem = MemoryObject(content="Decay Test", reinforcement_score=1.0)
    mem.decay(0.1)
    assert mem.reinforcement_score == 0.9
