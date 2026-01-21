import unittest
from evolutionary_framework.core.kernel import EvolutionarySystemKernel, initialize_system

class TestEvolutionarySystemKernel(unittest.TestCase):
    def setUp(self):
        self.kernel = EvolutionarySystemKernel()

    def test_process_experience(self):
        input_data = "user_interaction_event"
        result = self.kernel.process_experience(input_data)

        self.assertIn("timestamp", result)
        self.assertIn("system_metrics", result)
        self.assertIn("processing_results", result)

        metrics = result["system_metrics"]
        self.assertIn("evolution_epoch", metrics)
        self.assertGreater(metrics["evolution_epoch"], 0)

    def test_initialization_factory(self):
        system, declaration = initialize_system()

        self.assertIsInstance(system, EvolutionarySystemKernel)
        self.assertEqual(declaration["status"], "System Activated")
        # Check that one optimization cycle ran
        self.assertEqual(system.optimization_engine.optimization_epochs, 1)

if __name__ == '__main__':
    unittest.main()
