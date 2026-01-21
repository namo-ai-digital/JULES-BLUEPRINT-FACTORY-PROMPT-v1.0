import unittest
from evolutionary_framework.processing.multi_layer_processor import DimensionalDataProcessor

class TestDimensionalDataProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = DimensionalDataProcessor()

    def test_transform_data_structure(self):
        input_value = 10.0
        result = self.processor.transform_data(input_value)

        expected_layers = ['structural', 'cognitive', 'abstract', 'temporal', 'global']
        for layer in expected_layers:
            self.assertIn(layer, result)
            self.assertIn('scaled_perception', result[layer])
            self.assertIn('logarithmic_depth', result[layer])
            self.assertIn('euclidean_magnitude', result[layer])

    def test_calculation_correctness(self):
        # structural anchor is 1.0
        input_value = 3.0
        result = self.processor.transform_data(input_value)
        structural = result['structural']

        # scaled: 3 * 1 = 3
        self.assertAlmostEqual(structural['scaled_perception'], 3.0)
        # magnitude: sqrt(1^2 + 3^2) = sqrt(10)
        self.assertAlmostEqual(structural['euclidean_magnitude'], 3.16227766)

if __name__ == '__main__':
    unittest.main()
