"""
Routing Cycle Detector

A command-line tool for finding the longest routing cycle in large files
of routing claims. Each line represents a claim being routed between systems.
"""

__version__ = "1.0.0"
__author__ = "Thoughtful AI"

from .cycle_detector import find_longest_cycle
from .graph import canonicalize_cycle

__all__ = ["find_longest_cycle", "canonicalize_cycle"]
