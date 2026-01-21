import unittest
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from adaptive_resonance import AdaptiveResonanceController

class TestAdaptiveResonanceController(unittest.TestCase):
    def setUp(self):
        self.arc = AdaptiveResonanceController(dimension=3)

    def test_initialization(self):
        self.assertEqual(len(self.arc._internal_model), 3)
        self.assertEqual(self.arc.frequency, 0.5)

    def test_basic_processing(self):
        vec = [0.5, 0.5, 0.5]
        result = self.arc.process_signal(vec)

        self.assertIn("adjustment_vector", result)
        self.assertIn("resonance_score", result)
        self.assertIn("system_state", result)

        # Adaptation should happen
        self.assertNotEqual(self.arc._internal_model, [0.0, 0.0, 0.0])

    def test_input_validation(self):
        with self.assertRaises(ValueError):
            self.arc.process_signal([0.1]) # Wrong dimension

    def test_frequency_acceleration(self):
        # High dissonance (big change) should increase frequency (sample more often)
        # Input far from [0,0,0]
        vec = [1.0, 1.0, 1.0]
        self.arc.process_signal(vec)

        # Default starts at 0.5. High resonance -> frequency *= 1.05
        self.assertGreater(self.arc.frequency, 0.5)

    def test_frequency_dampening(self):
        # Low dissonance (small change) should decrease frequency (save battery)
        # Set internal model close to input first
        self.arc._internal_model = [0.9, 0.9, 0.9]
        vec = [0.9, 0.9, 0.9]

        self.arc.process_signal(vec)
        # Low resonance -> frequency *= 0.95
        self.assertLess(self.arc.frequency, 0.5)

if __name__ == '__main__':
    unittest.main()
