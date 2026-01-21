import math
from typing import Dict, Any, Union

class DimensionalDataProcessor:
    """
    Process data across multiple abstraction layers using defined anchors/weights.
    """

    def __init__(self):
        # Define anchors for different abstraction layers
        self.layer_anchors = {
            'structural': 1.0,
            'cognitive': 2.0,
            'abstract': 3.0,
            'temporal': 4.0,
            'global': 5.0
        }

    def transform_data(self, input_value: Union[float, int]) -> Dict[str, Dict[str, float]]:
        """
        Transforms scalar input across all defined layers.
        """
        transformed_output = {}
        for layer_name, anchor_weight in self.layer_anchors.items():
            transformed_output[layer_name] = self._process_layer(
                input_value, anchor_weight
            )
        return transformed_output

    def _process_layer(self, value: float, anchor_weight: float) -> Dict[str, float]:
        """
        Applies mathematical transformations for a specific layer.
        """
        # Ensure value is non-negative for sqrt/log operations
        safe_value = abs(value)

        return {
            'scaled_perception': safe_value * anchor_weight,
            'logarithmic_depth': math.log(anchor_weight + safe_value + 1.0), # Added +1 to avoid log(0)
            'euclidean_magnitude': math.sqrt(anchor_weight ** 2 + safe_value ** 2)
        }
