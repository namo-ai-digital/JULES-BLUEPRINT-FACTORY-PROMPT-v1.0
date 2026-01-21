"""
Adaptive Resonance Controller (ARC)
-----------------------------------
A standalone, self-tuning control module that dynamically adjusts internal parameters
based on input signal frequency and pattern resonance.

This module implements a feedback loop designed to stabilize systems exposed to
fluctuating environmental conditions or variable workloads.
"""

import math
import logging
import time
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field

# Configure logging
logger = logging.getLogger(__name__)

@dataclass
class ResonanceState:
    """Snapshot of the controller's current adaptive state."""
    current_frequency: float
    adaptation_rate: float
    stability_score: float
    last_adjustment: float

class AdaptiveResonanceController:
    """
    Core controller class. Maintains an internal 'harmony matrix' (model of ideal state)
    and adjusts it in real-time to match input patterns.
    """

    def __init__(self,
                 dimension: int = 8,
                 base_frequency: float = 0.5,
                 learning_rate: float = 0.1):
        """
        Args:
            dimension: The size of the parameter vector to control.
            base_frequency: The initial operating frequency (0.0 to 1.0).
            learning_rate: How aggressively the system adapts to new patterns.
        """
        self.dimension = dimension
        self.frequency = base_frequency
        self.adaptation_rate = learning_rate

        # The internal model representing the system's current configuration
        # In a real application, this maps to actual system weights/configs.
        self._internal_model: List[float] = [0.0] * dimension

        self.last_update = time.time()

    def process_signal(self, input_vector: List[float]) -> Dict[str, Any]:
        """
        Main entry point. Processes an incoming environmental signal and
        returns the necessary system adjustments.

        Args:
            input_vector: Normalized input data list [0.0 - 1.0].
                          Must match 'dimension' size.

        Returns:
            Dict containing the adaptation vector and new state metrics.
        """
        if len(input_vector) != self.dimension:
            raise ValueError(f"Input vector size {len(input_vector)} does not match dimension {self.dimension}")

        # 1. Calculate Resonance (Similarity/Error)
        resonance_score = self._calculate_resonance(input_vector)

        # 2. Compute Adaptation Vector
        adjustment = self._compute_adaptation(input_vector, resonance_score)

        # 3. Restructure Internal Model (Apply changes)
        self._restructure_model(adjustment)

        # 4. Update Frequency (Auto-tuning)
        self._update_frequency(resonance_score)

        return {
            "adjustment_vector": adjustment,
            "resonance_score": resonance_score,
            "system_state": self.get_state()
        }

    def get_state(self) -> ResonanceState:
        """Returns the current internal state of the controller."""
        return ResonanceState(
            current_frequency=self.frequency,
            adaptation_rate=self.adaptation_rate,
            stability_score=self._calculate_stability(),
            last_adjustment=time.time() - self.last_update
        )

    def _calculate_resonance(self, input_vector: List[float]) -> float:
        """
        Calculates how well the input matches the current internal model.
        Higher score = greater dissonance (needs more adaptation).
        """
        # Euclidian distance as a proxy for 'dissonance'
        distance = math.sqrt(sum((i - m) ** 2 for i, m in zip(input_vector, self._internal_model)))

        # Normalize to 0-1 range (approximate)
        # Using a sigmoid-like curve to dampen extreme values
        resonance = 1.0 - (1.0 / (1.0 + distance))
        return resonance

    def _compute_adaptation(self, input_vector: List[float], resonance: float) -> List[float]:
        """
        Determines the direction and magnitude of change needed.
        """
        # The adjustment is proportional to the difference * adaptation_rate * resonance
        # High resonance (dissonance) triggers larger changes.
        adjustments = []
        for i, m in zip(input_vector, self._internal_model):
            delta = (i - m)
            step = delta * self.adaptation_rate * (1.0 + resonance)
            adjustments.append(step)
        return adjustments

    def _restructure_model(self, adjustment: List[float]) -> None:
        """
        Applies the calculated adjustments to the internal model.
        """
        for i in range(self.dimension):
            self._internal_model[i] += adjustment[i]
            # Clip to ensure stability [0, 1]
            self._internal_model[i] = max(0.0, min(1.0, self._internal_model[i]))
        self.last_update = time.time()

    def _update_frequency(self, resonance: float) -> None:
        """
        Adjusts the operating frequency based on recent stability.

        Logic:
        - High Resonance (High Change/Instability) -> Increase Frequency (Sample more often to catch up)
        - Low Resonance (Stability/Calm) -> Decrease Frequency (Save resources/battery)
        """
        if resonance > 0.5:
            # System is unstable/changing rapidly: Increase sampling rate
            self.frequency *= 1.05
        else:
            # System is stable: Reduce sampling rate to conserve resources
            self.frequency *= 0.95

        self.frequency = max(0.1, min(1.0, self.frequency))

    def _calculate_stability(self) -> float:
        """Returns a metric of how stable the internal model is (variance)."""
        mean = sum(self._internal_model) / self.dimension
        variance = sum((x - mean) ** 2 for x in self._internal_model) / self.dimension
        return 1.0 - math.sqrt(variance)  # 1.0 = perfectly uniform/stable

if __name__ == "__main__":
    # Simple demonstration
    print("Initializing Adaptive Resonance Controller...")
    arc = AdaptiveResonanceController(dimension=4)

    # Simulate a changing environment
    inputs = [
        [0.1, 0.1, 0.1, 0.1],  # Calm
        [0.8, 0.1, 0.5, 0.2],  # Spike
        [0.8, 0.2, 0.5, 0.2],  # Sustained Spike
        [0.1, 0.1, 0.1, 0.1]   # Return to Calm
    ]

    for i, vec in enumerate(inputs):
        result = arc.process_signal(vec)
        print(f"\nStep {i+1} Input: {vec}")
        print(f"  Resonance: {result['resonance_score']:.4f}")
        print(f"  Freq: {result['system_state'].current_frequency:.4f}")
        print(f"  Model: {[round(x, 2) for x in arc._internal_model]}")
