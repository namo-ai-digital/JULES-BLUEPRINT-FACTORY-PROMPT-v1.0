from typing import Dict, Any, Tuple
from evolutionary_framework.core.state_manager import DynamicStateController
from evolutionary_framework.learning.recursive_learning import RecursiveKnowledgeIntegrator
from evolutionary_framework.processing.multi_layer_processor import DimensionalDataProcessor
from evolutionary_framework.optimization.evolution_engine import AdaptiveOptimizationEngine
from evolutionary_framework.utils.math_utils import get_adjusted_timestamp

class EvolutionarySystemKernel:
    """
    The central orchestrator that integrates state, learning, processing, and optimization modules.
    """

    def __init__(self):
        self.state_controller = DynamicStateController()
        self.learning_integrator = RecursiveKnowledgeIntegrator()
        self.data_processor = DimensionalDataProcessor()
        self.optimization_engine = AdaptiveOptimizationEngine()
        self.initialization_timestamp = get_adjusted_timestamp()

    def process_experience(self, input_data: Any) -> Dict[str, Any]:
        """
        Orchestrates the processing of an experience through the system's modules.
        """
        # 1. Perceive: Process input through state dimensions
        perception_result = self.state_controller.process_input_vector(input_data)

        # 2. Learn: Integrate the perception into knowledge base
        learning_result = self.learning_integrator.ingest_data(perception_result)

        # 3. Transform: Apply multi-layer processing to the learned structure
        # We extract a scalar value for transformation, e.g., depth_score
        transform_input = learning_result.get('depth_score', 1.0)
        transformation_result = self.data_processor.transform_data(transform_input)

        # 4. Evolve: Run an optimization cycle
        evolution_result = self.optimization_engine.run_optimization_cycle()

        # 5. Synthesize
        return self._synthesize_output(
            perception_result,
            learning_result,
            transformation_result,
            evolution_result
        )

    def _synthesize_output(self, perception: Dict, learning: Dict, transformation: Dict, evolution: Dict) -> Dict[str, Any]:
        """
        Synthesizes the results from all modules into a coherent system state snapshot.
        """
        return {
            "timestamp": get_adjusted_timestamp(),
            "system_metrics": {
                "evolution_epoch": evolution['epoch'],
                "complexity_index": evolution['complexity_index'],
                "responsiveness": self.state_controller.responsiveness_index
            },
            "processing_results": {
                "perception_summary": perception.get('synthesis_score'),
                "learning_depth": learning.get('depth_score'),
                "dimensional_transform": transformation
            }
        }

def initialize_system() -> Tuple[EvolutionarySystemKernel, Dict[str, Any]]:
    """
    Factory function to initialize and activate the system.
    """
    system = EvolutionarySystemKernel()

    # Run an initial evolution cycle to prime the system
    system.optimization_engine.run_optimization_cycle()

    declaration = {
        "status": "System Activated",
        "initial_responsiveness": system.state_controller.responsiveness_index,
        "optimization_capability": "Adaptive",
        "dimensional_capacity": system.state_controller.dimensionality,
        "purpose": "Autonomous Recursive Evolution"
    }

    return system, declaration
