import sys
from aetheros_nexus.services.emotional_layer import auto_tag_emotion

def on_memory_write(memory_id: str):
    """
    Simulates the Firestore Cloud Function trigger.
    In a real Cloud Function, this would be wrapped in a firebase-functions handler.
    """
    print(f"Triggering emotional analysis for memory ID: {memory_id}")
    try:
        auto_tag_emotion(memory_id)
        print(f"Analysis and update complete for memory ID: {memory_id}")
    except Exception as e:
        print(f"Error processing memory ID {memory_id}: {e}")

if __name__ == "__main__":
    # Simple CLI for testing manually
    if len(sys.argv) > 1:
        on_memory_write(sys.argv[1])
    else:
        print("Usage: python -m aetheros_nexus.functions <memory_id>")
