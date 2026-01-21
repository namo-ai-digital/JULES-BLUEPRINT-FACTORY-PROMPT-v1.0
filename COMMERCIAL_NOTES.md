# Commercial Notes

## Licensing
This codebase is provided under the MIT License. It is free for commercial and private use, modification, and distribution.

## Architecture & Scalability

### Firestore Usage
The system relies heavily on Firestore's real-time updates and flexible schema.
*   **Writes**: Each `recall_memory` operation triggers a Batch Write to update `usageCount` and `importance`. In high-traffic scenarios (`> 500 writes/second`), this could hit Firestore limits. Consider moving the update logic to a background task (e.g., Cloud Pub/Sub) to buffer writes.
*   **Reads**: The `recall_memory` function performs a query based on `importance`. As the collection grows, ensure Composite Indexes are created as specified in the documentation to maintain performance.

### Integration Recommendations
1.  **Full-Text Search**: The current implementation performs a text containment check (`query in m_obj.event`) on the application side after fetching top results by importance. For strict text relevance, integrate **Algolia** or **Elasticsearch**.
2.  **AI Enhancement**:
    *   **Vertex AI**: Use for generating `psycheEvolution` insights from raw `event` text before storage.
    *   **Gemini Pro**: Use to analyze `relationalShift` and generate adaptive responses.

### Maintenance
*   **Scheduled Tuning**: The `perform_scheduled_tuning` function is designed to run periodically (e.g., every 24 hours). Ensure this is deployed as a Cloud Function with a timeout sufficient for the collection size, or implement cursor-based pagination for processing.
*   **Schema Evolution**: The system supports adding new dimensions dynamically. Use `MemoryEvolution.evolve_schema` carefully on large datasets as it performs a batch update across documents.

## Disclaimer
This system is a deterministic software algorithm. Terms like "Memory", "Psyche", and "Evolution" refer to data structures and statistical weight adjustments, not biological or sentient processes.
