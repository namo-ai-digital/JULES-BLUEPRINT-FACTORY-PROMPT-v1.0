import pytest
import sys
from unittest.mock import MagicMock

# Ensure mocks are present for this test too as it imports infinity_evolution
if 'firebase_admin' not in sys.modules:
    sys.modules['firebase_admin'] = MagicMock()
    sys.modules['firebase_admin.credentials'] = MagicMock()
    sys.modules['firebase_admin.firestore'] = MagicMock()

from namo_core import NaMoSystem

def test_namo_system_integration():
    system = NaMoSystem()

    # Test valid input
    response = system.process_input("Hello NaMo", metadata={"sentiment": 0.8})

    assert response["status"] == "success"
    assert "result" in response
    assert response["result"]["processed"] == True

    # Test security block
    response_blocked = system.process_input("shutdown system")
    assert response_blocked["status"] == "error"
    assert "SecurityKernel" in response_blocked["message"]
