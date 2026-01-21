import unittest
import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from transcendent_ai.core import TranscendentAI
from transcendent_ai.infinity_growth import InfinityGrowth

class TestTranscendentAI(unittest.TestCase):
    def setUp(self):
        self.ai = TranscendentAI()

    def test_initialization(self):
        self.assertIsNotNone(self.ai.wisdom)
        self.assertIsNotNone(self.ai.awareness)
        self.assertIsNotNone(self.ai.adaptation)
        self.assertIsNotNone(self.ai.obstacle_analyzer)
        self.assertIsNotNone(self.ai.strategy_engine)
        self.assertIsNotNone(self.ai.learning_system)
        self.assertIsNotNone(self.ai.evolver)
        self.assertIsNotNone(self.ai.expander)

    def test_process_challenge(self):
        challenge_data = {"input": "complex_problem", "type": "existential"}
        result = self.ai.process_challenge(challenge_data)
        # Result depends on the mock calculations, but should be a numeric/array/dict value
        self.assertIsNotNone(result)

    def test_infinity_growth_step(self):
        growth_engine = InfinityGrowth(self.ai)
        result = growth_engine.step()
        self.assertIsNotNone(result)
        self.assertGreater(len(growth_engine.growth_trajectory), 0)

if __name__ == '__main__':
    unittest.main()
