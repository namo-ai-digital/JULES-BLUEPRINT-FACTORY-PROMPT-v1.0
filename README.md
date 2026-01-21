# NaMo System - Infinite Evolution AI Framework

## Overview

The NaMo System is a sophisticated AI architecture designed for autonomous evolution, multidimensional memory management, and dynamic state optimization. It is composed of several core modules that work in unison to provide a robust cognitive framework.

## Components

### 1. Infinity Evolution (`infinity_evolution`)
Handles long-term memory persistence and self-learning capabilities. It utilizes a Firestore-backed storage mechanism (with in-memory fallback) to store `MemoryObject`s, supporting self-reinforcement cycles.

### 2. Aetheros Nexus (`aetheros_nexus`)
A multidimensional memory nexus that acts as the central hub for data interconnectivity. It supports atomic batch updates and connects various memory strata using a clean repository pattern.

### 3. Evolutionary Framework (`evolutionary_framework`)
The engine for state management and algorithmic growth. It implements the "8-Layer Algorithm" (inspired by the Bahung chant structure) using mathematical constants ($\phi$, $e$) to drive system optimization and adaptation.

### 4. NaMo Core (`namo_core`)
The integration layer that houses the Emotional Engine and the Security Kernel ("Forbidden Core"). It orchestrates the interaction between the memory systems and the evolutionary logic.

## Installation

```bash
pip install .
```

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT License
