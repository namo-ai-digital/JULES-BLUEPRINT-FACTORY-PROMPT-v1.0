from typing import Any, Dict
from infinity_evolution import MemoryManager
from aetheros_nexus import NexusService, NexusRepository
from evolutionary_framework import BahungAlgorithm, DynamicStateController
from .emotion import EmotionalEngine
from .security import SecurityKernel

class NaMoSystem:
    """
    The main integration class for the NaMo Core System.
    """
    def __init__(self):
        # Initialize Subsystems
        self.memory = MemoryManager()
        self.nexus = NexusService(NexusRepository())
        self.evolution = BahungAlgorithm()
        self.state_controller = DynamicStateController()
        self.emotion = EmotionalEngine()
        self.security = SecurityKernel()

    def process_input(self, input_text: str, metadata: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Main processing pipeline.
        """
        if not metadata:
            metadata = {}

        # 1. Security Check
        if not self.security.validate_command(input_text):
            return {"status": "error", "message": "Command rejected by SecurityKernel"}

        # 2. Update Dynamic State
        self.state_controller.update(delta_time=1.0) # Placeholder time step

        # 3. Emotional Processing
        current_emotion = self.emotion.process_stimulus(metadata)

        # 4. Memory Recall
        related_memories = self.memory.recall_memory(input_text)

        # 5. Core Processing (8-Layer Algorithm)
        # Prepare context for processing
        context = {
            "input": input_text,
            "emotion": current_emotion,
            "memories": [m.content for m in related_memories],
            "system_state": self.state_controller.get_state()
        }

        result = self.evolution.process(context)

        # 6. Memory Storage (Learning)
        # Store the interaction as a new memory
        self.memory.store_memory(content=f"Input: {input_text} -> Result: {result}", tags=["interaction"])

        # 7. Nexus Update (Multidimensional Linkage)
        # Create a node for this interaction
        node = self.nexus.create_node(dimension="interactions", payload=result)
        # Link to related memory nodes (conceptual)

        return {
            "status": "success",
            "result": result,
            "system_state": self.state_controller.get_state()
        }
