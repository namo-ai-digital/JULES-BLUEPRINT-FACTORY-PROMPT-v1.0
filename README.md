# Adaptive Resonance Controller (ARC)

## Problem Solved

In dynamic environments (e.g., cloud auto-scaling, sensor networks, or algorithmic trading), static configuration parameters often lead to inefficiency or instability. Systems need to "tune" themselves in real-time.

The **Adaptive Resonance Controller (ARC)** provides a feedback-loop mechanism that detects the "dissonance" (error/deviation) between the system's current state and the incoming environmental signal. It then calculates the optimal adjustment vector to re-align the system, ensuring continuous stability and adaptability.

## Conceptual Overview

The module operates on a "Resonance" principle:
1.  **Input**: Receives a multi-dimensional signal vector (the environment).
2.  **Resonance Check**: Measures the distance between the signal and the internal model.
3.  **Adaptation**: If the distance is large (high dissonance), the system adapts aggressively. If small, it makes micro-adjustments.
4.  **Frequency Tuning**: The controller automatically throttles its update frequency—slowing down during turbulence to prevent oscillation, and speeding up during calm periods for efficiency.

## Input / Output Specification

### Input
*   **`input_vector`** (`List[float]`): A normalized list of floats (0.0 to 1.0) representing the current environmental readings. The length must match the initialized `dimension`.

### Output
*   **`adjustment_vector`** (`List[float]`): The calculated delta values that should be applied to your target system's parameters.
*   **`resonance_score`** (`float`): A metric (0.0 - 1.0) indicating how "surprised" the system was by the input.
*   **`system_state`** (`Object`): Telemetry data including current operating frequency and stability score.

## Example Usage

```python
from src.adaptive_resonance import AdaptiveResonanceController

# 1. Initialize for a system with 4 control parameters
#    (e.g., CPU Limit, RAM Limit, Thread Count, Cache TTL)
controller = AdaptiveResonanceController(dimension=4)

# 2. Receive telemetry from your system (normalized)
current_load_metrics = [0.8, 0.6, 0.9, 0.2]

# 3. Process the signal
result = controller.process_signal(current_load_metrics)

# 4. Apply the calculated adjustments to your configuration
adjustments = result['adjustment_vector']
print(f"Recommended adjustments: {adjustments}")
# > Recommended adjustments: [0.08, 0.06, 0.09, 0.02] ...

# 5. Monitor stability
print(f"System Stability: {result['system_state'].stability_score}")
```

## Integration Notes

*   **Normalization**: For best results, normalize all your input data to a 0.0 - 1.0 range before passing it to the controller.
*   **State Persistence**: The internal model is in-memory. To persist state across restarts, save the `_internal_model` list to a database/file and reload it upon initialization.
