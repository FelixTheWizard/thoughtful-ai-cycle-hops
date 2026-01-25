"""
Graph utilities for cycle detection.
"""

from typing import List, Tuple


def canonicalize_cycle(cycle: List[str]) -> Tuple[str, ...]:
    """
    Convert a cycle to its canonical representation.
    
    Rotates the cycle to start with the lexicographically smallest node.
    This ensures that cycles like [B, C, A] and [A, B, C] are treated as the same.
    
    Args:
        cycle: List of nodes representing a cycle (may include duplicate start/end)
        
    Returns:
        Canonical tuple representation of the cycle
        
    Example:
        >>> canonicalize_cycle(['B', 'C', 'A', 'B'])
        ('A', 'B', 'C')
    """
    if not cycle:
        return tuple()
    
    # Remove duplicate start/end node if present
    if len(cycle) > 1 and cycle[0] == cycle[-1]:
        cycle = cycle[:-1]
    
    if not cycle:
        return tuple()
    
    # Find the index of the smallest node
    min_node = min(cycle)
    min_idx = cycle.index(min_node)
    
    # Rotate to start with smallest node
    canonical = cycle[min_idx:] + cycle[:min_idx]
    return tuple(canonical)
