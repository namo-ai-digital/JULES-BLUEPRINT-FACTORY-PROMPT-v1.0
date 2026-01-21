import sys
from unittest.mock import MagicMock, patch, ANY

# Mocking modules before import since they are not installed in the environment
mock_firebase_admin = MagicMock()
sys.modules["firebase_admin"] = mock_firebase_admin
sys.modules["firebase_admin.firestore"] = MagicMock()

mock_google = MagicMock()
mock_firestore = MagicMock()
sys.modules["google"] = mock_google
sys.modules["google.cloud"] = MagicMock()
sys.modules["google.cloud.firestore"] = mock_firestore

import unittest
from datetime import datetime

# Import after mocking
from infinity_evolution.core import InfinityMemorySystem
from infinity_evolution.models import MemoryObject

class TestInfinityMemorySystem(unittest.TestCase):
    def setUp(self):
        self.mock_db = MagicMock()
        self.mock_collection = MagicMock()
        self.mock_db.collection.return_value = self.mock_collection
        self.system = InfinityMemorySystem(db=self.mock_db)

    def test_create_memory(self):
        memory = MemoryObject(
            event="User discovered a new star",
            emotion="joy",
            timestamp=datetime(2023, 1, 1)
        )

        # Mock add return value (timestamp, doc_ref)
        mock_doc_ref = MagicMock()
        mock_doc_ref.id = "mem123"
        self.mock_collection.add.return_value = (None, mock_doc_ref)

        mem_id = self.system.create_memory(memory)

        self.assertEqual(mem_id, "mem123")
        self.mock_collection.add.assert_called_once()
        args, _ = self.mock_collection.add.call_args
        data = args[0]
        self.assertEqual(data['event'], "User discovered a new star")
        self.assertEqual(data['importance'], 1.0)
        self.assertEqual(data['dimensionWeights']['event'], 1.0)

    def test_recall_memory(self):
        # Mock query
        mock_query = MagicMock()
        self.mock_collection.order_by.return_value = mock_query
        mock_query.limit.return_value = mock_query
        mock_query.where.return_value = mock_query

        # Mock docs
        doc1 = MagicMock()
        doc1.id = "doc1"
        doc1.to_dict.return_value = {
            "event": "I love coding",
            "emotion": "joy",
            "importance": 1.0,
            "usageCount": 0,
            "dimensionWeights": {"emotion": 1.0},
            "overlappingMemory": []
        }

        doc2 = MagicMock()
        doc2.id = "doc2"
        doc2.to_dict.return_value = {
            "event": "I hate bugs",
            "emotion": "frustration",
            "importance": 1.0,
            "usageCount": 0,
            "dimensionWeights": {"emotion": 0.5},
            "overlappingMemory": []
        }

        mock_query.stream.return_value = [doc1, doc2]

        # Mock Batch
        mock_batch = MagicMock()
        self.mock_db.batch.return_value = mock_batch

        # Call recall
        results = self.system.recall_memory("coding", emotion_filter="joy")

        # Check results
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['id'], "doc1")
        self.assertEqual(results[0]['score'], 2.0)

        # Check updates (Self Learning)
        mock_batch.update.assert_any_call(doc1.reference, {
            'usageCount': 1,
            'lastAccessed': ANY,
            'importance': 1.2,
            'dimensionWeights.emotion': 1.05
        })

        mock_batch.commit.assert_called_once()

    def test_delete_memory(self):
        # Mock references
        mock_batch = MagicMock()
        self.mock_db.batch.return_value = mock_batch

        # Mock related docs query
        mock_query = MagicMock()
        self.mock_collection.where.return_value = mock_query

        related_doc = MagicMock()
        related_doc.to_dict.return_value = {'overlappingMemory': ['target_id', 'other_id']}
        mock_query.stream.return_value = [related_doc]

        self.system.delete_memory('target_id')

        # Check overlapping removed
        mock_batch.update.assert_called()
        args, _ = mock_batch.update.call_args
        self.assertIn('overlappingMemory', args[1])

        # Check delete called
        mock_batch.delete.assert_called()

if __name__ == '__main__':
    unittest.main()
