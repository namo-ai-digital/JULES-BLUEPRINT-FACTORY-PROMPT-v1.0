import unittest
from evolutionary_framework.core.state_manager import DynamicStateController

class TestDynamicStateController(unittest.TestCase):
    def setUp(self):
        self.controller = DynamicStateController()

    def test_initialization(self):
        self.assertEqual(self.controller.responsiveness_index, 0.0)
        self.assertEqual(self.controller.dimensionality, 7)

    def test_expand_capacity(self):
        new_responsiveness = self.controller.expand_capacity()
        self.assertGreater(new_responsiveness, 0.0)
        self.assertGreater(self.controller.dimensionality, 7)

    def test_process_input_vector(self):
        input_data = "test_data"
        result = self.controller.process_input_vector(input_data)
        self.assertIn("layer_count", result)
        self.assertIn("synthesis_score", result)
        self.assertEqual(result["layer_count"], 7)

if __name__ == '__main__':
    unittest.main()
