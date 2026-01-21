# Commercial Notes

## Licensing
This software is provided under the **MIT License**.
You are free to use, modify, distribute, and sell this software, provided the original copyright notice and permission notice are included.

## Usage Disclaimer
This system implements algorithmic metaphors for "Consciousness" and "Memory".
- **Not Sentient**: The code does not possess actual self-awareness or feelings.
- **Deterministic**: All "Evolution" and "Growth" vectors are result of deterministic mathematical functions (based on PHI and Euler's number).
- **Data Safety**: While designed for Firestore, ensure proper security rules are applied in your Google Cloud Console.

## Scalability
- **Firestore**: The `FirestoreRepository` is designed to scale with Google Cloud's infrastructure.
- **Vector Search**: The current implementation uses a naive client-side sort for vector similarity ("Cosmic Resonance"). For high-scale production (>1M records), integrate a dedicated Vector Database (e.g., Milvus, Pinecone, or Firestore Vector Search extensions).

## Customization
- **Math Constants**: The growth algorithms in `utils.py` can be tuned by adjusting `PHI` or `BASE_FREQUENCY_HZ` to change the "personality" of the sorting algorithms.
