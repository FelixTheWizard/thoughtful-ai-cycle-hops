#!/usr/bin/env python3
"""
Legacy entry point for routing-cycle-detector.

This file is kept for backward compatibility.
For the new package structure, use: python -m routing_cycle_detector.cli
"""

import sys

# Handle both development (src.routing_cycle_detector) and installed (routing_cycle_detector) scenarios
try:
    from routing_cycle_detector.cli import main
except ImportError:
    # Development mode: package not installed, try src path
    try:
        from src.routing_cycle_detector.cli import main
    except ImportError:
        print("Error: Could not import routing_cycle_detector. Make sure you're running from the project root or the package is installed.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    sys.exit(main())
