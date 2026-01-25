# Project Structure

## Overview

This project has been restructured into a professional command-line tool with a clean, modular architecture.

## Directory Structure

```
.
├── src/
│   └── routing_cycle_detector/
│       ├── __init__.py          # Package initialization and exports
│       ├── cli.py                # Command-line interface with argparse
│       ├── processor.py         # File processing and graph building
│       ├── cycle_detector.py    # Cycle detection algorithms
│       └── graph.py             # Graph utilities (canonicalization)
├── my_solution.py               # Legacy entry point (backward compatibility)
├── setup.py                     # Package installation configuration
├── MANIFEST.in                  # Package manifest
├── README.md                    # Project documentation
├── Pipfile                      # Python dependencies (pipenv)
└── .gitignore                   # Git ignore rules

```

## Module Responsibilities

### `graph.py`
- **Purpose**: Graph utility functions
- **Functions**:
  - `canonicalize_cycle()`: Normalizes cycle representations to avoid duplicates

### `cycle_detector.py`
- **Purpose**: Core cycle detection algorithm
- **Functions**:
  - `find_longest_cycle()`: Finds the longest simple cycle in a directed graph using DFS

### `processor.py`
- **Purpose**: File processing and orchestration
- **Classes**:
  - `RoutingCycleProcessor`: Handles file streaming, graph building, and result tracking

### `cli.py`
- **Purpose**: Command-line interface
- **Functions**:
  - `create_parser()`: Sets up argparse with help text and examples
  - `main()`: Entry point with proper error handling and exit codes

## Usage

### As a Module
```python
from routing_cycle_detector import find_longest_cycle
from routing_cycle_detector.processor import RoutingCycleProcessor

processor = RoutingCycleProcessor()
claim_id, status_code, length = processor.process_file("input.txt")
```

### As a CLI Tool
```bash
# Using the module directly
python -m src.routing_cycle_detector.cli input.txt

# Using the legacy entry point
python my_solution.py input.txt

# After installation (if installed)
routing-cycle-detector input.txt
```

## Benefits of This Structure

1. **Modularity**: Each component has a single, clear responsibility
2. **Testability**: Easy to unit test individual components
3. **Maintainability**: Clear separation of concerns
4. **Extensibility**: Easy to add new features or algorithms
5. **Professional**: Follows Python packaging best practices
6. **CLI Features**: Proper argument parsing, help text, version info, error handling

## Installation

For development:
```bash
pipenv install
```

For production (after setup):
```bash
pip install -e .
```

## Testing

The solution has been tested with:
- Large input files (11M+ lines)
- Various edge cases (no cycles, self-loops, multiple cycles, etc.)
- All tests pass successfully
