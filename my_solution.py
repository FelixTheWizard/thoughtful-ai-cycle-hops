#!/usr/bin/env python3
"""
Legacy entry point for routing-cycle-detector.

This file is kept for backward compatibility.
For the new package structure, use: python -m routing_cycle_detector.cli
"""

import sys
from src.routing_cycle_detector.cli import main

if __name__ == "__main__":
    sys.exit(main())
