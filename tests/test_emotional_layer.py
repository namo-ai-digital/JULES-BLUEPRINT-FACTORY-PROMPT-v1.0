import unittest
from unittest.mock import MagicMock, patch
import sys
from datetime import datetime

# Pre-import to ensure modules are loaded and patchable
import aetheros_nexus.services.emotional_layer

class TestEmotionalLayer(unittest.TestCase):

    @patch('aetheros_nexus.services.emotional_layer.get_firestore_client')
    @patch('aetheros_nexus.services.emotional_layer.ai_service')
    def test_auto_tag_emotion(self, mock_ai_service, mock_get_db):
        from aetheros_nexus.services.emotional_layer import auto_tag_emotion

        # Setup DB Mock
        mock_db = MagicMock()
        mock_get_db.return_value = mock_db
        mock_doc_ref = MagicMock()
        mock_db.collection.return_value.document.return_value = mock_doc_ref

        # Setup Existing Doc
        mock_snapshot = MagicMock()
        mock_snapshot.exists = True
        mock_snapshot.id = "mem1"
        mock_snapshot.to_dict.return_value = {
            "event": "I am so happy today",
            "emotion_tag": "neutral",
            "emotionshifttrace": [],
            "timestamp": datetime.now()
        }
        mock_doc_ref.get.return_value = mock_snapshot

        # Setup AI Service Mock
        mock_ai_service.analyze_sentiment.return_value = ("joy", 0.9)

        # Run
        auto_tag_emotion("mem1")

        # Verify
        mock_doc_ref.update.assert_called_once()
        args = mock_doc_ref.update.call_args[0][0]
        self.assertEqual(args['emotion_tag'], 'joy')
        self.assertEqual(args['emotion_intensity'], 0.9)
        self.assertEqual(len(args['emotionshifttrace']), 1)
        self.assertEqual(args['emotionshifttrace'][0]['from'], 'neutral')
        self.assertEqual(args['emotionshifttrace'][0]['to'], 'joy')

    @patch('aetheros_nexus.services.emotional_layer.get_firestore_client')
    def test_recall_emotional_memory(self, mock_get_db):
        from aetheros_nexus.services.emotional_layer import recall_emotional_memory

        # Setup DB Mock
        mock_db = MagicMock()
        mock_get_db.return_value = mock_db
        mock_query = MagicMock()
        mock_db.collection.return_value.where.return_value = mock_query
        mock_query.where.return_value = mock_query
        mock_query.order_by.return_value.limit.return_value = mock_query

        # Mock Results
        doc1 = MagicMock()
        doc1.id = "1"
        doc1.to_dict.return_value = {"event": "sad memory", "emotion_intensity": 0.8, "importance": 1.0}

        doc2 = MagicMock()
        doc2.id = "2"
        doc2.to_dict.return_value = {"event": "happy memory", "emotion_intensity": 0.5, "importance": 1.0}

        mock_query.stream.return_value = [doc1, doc2]

        # Run
        results = recall_emotional_memory("sad")

        # Verify
        # doc1 score: 0.8 + 1.0 (text match) = 1.8
        # doc2 score: 0.5 + 0.0 = 0.5
        self.assertEqual(results[0]['id'], "1")
        self.assertEqual(results[1]['id'], "2")
        self.assertGreater(results[0]['score'], results[1]['score'])

        # Verify updates (self-learning)
        doc1.reference.update.assert_called()

    @patch('aetheros_nexus.services.emotional_layer.get_firestore_client')
    @patch('aetheros_nexus.services.emotional_layer.ai_service')
    def test_reflect_emotion(self, mock_ai_service, mock_get_db):
        from aetheros_nexus.services.emotional_layer import reflect_emotion

        # Setup DB Mock
        mock_db = MagicMock()
        mock_get_db.return_value = mock_db
        mock_doc_ref = MagicMock()
        mock_db.collection.return_value.document.return_value = mock_doc_ref

        mock_snapshot = MagicMock()
        mock_snapshot.exists = True
        mock_snapshot.to_dict.return_value = {
            "event": "test event",
            "emotion_tag": "joy",
            "psycheEvolution": []
        }
        mock_doc_ref.get.return_value = mock_snapshot

        # Setup AI
        mock_ai_service.analyze_emotion_reflection.return_value = "Deep insight"

        # Run
        insight = reflect_emotion("mem1")

        # Verify
        self.assertEqual(insight, "Deep insight")
        mock_doc_ref.update.assert_called_once()
        args = mock_doc_ref.update.call_args[0][0]
        self.assertEqual(len(args['psycheEvolution']), 1)
        self.assertEqual(args['psycheEvolution'][0]['insight'], "Deep insight")

if __name__ == '__main__':
    unittest.main()
