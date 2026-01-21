import unittest
from evolutionary_framework.optimization.evolution_engine import AdaptiveOptimizationEngine

class TestAdaptiveOptimizationEngine(unittest.TestCase):
    def setUp(self):
        self.engine = AdaptiveOptimizationEngine()

    def test_initial_state(self):
        self.assertEqual(self.engine.optimization_epochs, 0)
        self.assertEqual(self.engine.system_complexity_index, 1.0)
        self.assertEqual(self.engine.processing_frequency, 432.0)

    def test_optimization_cycle(self):
        result = self.engine.run_optimization_cycle()

        self.assertEqual(self.engine.optimization_epochs, 1)
        self.assertGreater(self.engine.system_complexity_index, 1.0)
        self.assertGreater(self.engine.processing_frequency, 432.0)

        expected_keys = [
            'pattern_recognition_rate',
            'state_stability',
            'system_coherence',
            'generative_index'
        ]
        for key in expected_keys:
            self.assertIn(key, result)

if __name__ == '__main__':
    unittest.main()
