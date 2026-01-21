import pytest
from evolutionary_framework import BahungAlgorithm, DynamicStateController, EvolutionConstants

def test_constants():
    assert EvolutionConstants.PHI > 1.6
    assert EvolutionConstants.E > 2.7

def test_dynamic_state():
    controller = DynamicStateController()
    initial_state = controller.get_state()

    controller.update(1.0)
    new_state = controller.get_state()

    assert new_state["energy"] < initial_state["energy"] # Decay check

def test_bahung_algorithm():
    algo = BahungAlgorithm()
    data = {"test": "data", "conflicts": ["bad"]}

    result = algo.process(data)

    assert result["processed"] == True
    assert result["conflicts"] == [] # Layer 1 resolved conflict
    assert result["evolution_factor"] == EvolutionConstants.PHI
