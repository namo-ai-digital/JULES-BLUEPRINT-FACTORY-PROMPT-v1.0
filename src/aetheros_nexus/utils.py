import hashlib
import time
import math
from typing import List, Dict, Any

# Mathematical Constants for Algorithmic Growth
PHI = 1.618033988749895  # Golden Ratio
E = 2.718281828459045    # Euler's Number
BASE_FREQUENCY_HZ = 432.0  # Base resonance frequency

def generate_cosmic_signature(data_points: List[str]) -> str:
    """
    Generates a unique cryptographic signature based on input data points.

    Args:
        data_points: A list of string segments to be hashed.

    Returns:
        A SHA-256 hash string representing the unique signature.
    """
    raw_data = "|".join(data_points).encode('utf-8')
    timestamp_salt = str(time.time_ns()).encode('utf-8')

    hasher = hashlib.sha256()
    hasher.update(raw_data)
    hasher.update(timestamp_salt)

    return hasher.hexdigest()

def calculate_resonance(spectrum: Dict[str, float]) -> float:
    """
    Calculates the resonance value (0-100) based on emotional spectrum.
    Uses PHI to weight the harmony of the values.
    """
    if not spectrum:
        return 0.0

    # Calculate geometric mean weighted by PHI
    product = 1.0
    count = 0
    for key, value in spectrum.items():
        # Normalize and weight
        weighted_val = (value * PHI) % 1.0  # Modulation
        product *= (1.0 + weighted_val)
        count += 1

    if count == 0:
        return 0.0

    resonance = (math.pow(product, 1/count) - 1.0) * 100.0
    return min(max(resonance, 0.0), 100.0)

def vector_similarity(v1: List[float], v2: List[float]) -> float:
    """
    Calculates cosine similarity between two vectors.
    """
    if not v1 or not v2 or len(v1) != len(v2):
        return 0.0

    dot_product = sum(a * b for a, b in zip(v1, v2))
    norm_a = math.sqrt(sum(a * a for a in v1))
    norm_b = math.sqrt(sum(b * b for b in v2))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)
