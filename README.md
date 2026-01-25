# Routing Cycle Detector

A command-line tool for finding the longest routing cycle in large files of routing claims.

## Overview

This tool processes files containing routing information between systems and identifies the longest cycle where:

- All hops share the same `claim_id`
- All hops share the same `status_code`
- The hops form a closed loop (returning to the original system)

## Installation

### From Source

```bash
pip install -e .
```

### Development Setup

```bash
pipenv install
```

## Usage

### Modern Usage (Recommended)

After installation:

```bash
routing-cycle-detector <input_file>
```

Or using Python module directly:

```bash
python -m src.routing_cycle_detector.cli <input_file>
```

### Legacy Usage

For backward compatibility, you can also use the original script:

```bash
python my_solution.py <input_file>
```

### Example

```bash
$ routing-cycle-detector input.txt
123,197,3
```

Or with the legacy script:

```bash
$ python my_solution.py input.txt
123,197,3
```

## Input Format

Each line in the input file should follow this format:

```
<source_system>|<destination_system>|<claim_id>|<status_code>
```

Example:

```
Epic|Availity|123|197
Availity|Optum|123|197
Optum|Epic|123|197
```

## Output Format

The tool outputs a single line:

```
<claim_id>,<status_code>,<cycle_length>
```

If no cycles are found:

```
0,0,0
```

## Features

- **Memory Efficient**: Streams through large files without loading everything into memory
- **Fast**: Optimized cycle detection algorithm
- **Robust**: Handles malformed lines and edge cases gracefully
- **Scalable**: Tested on files with 11+ million lines

## Performance

- Processes ~11 million lines in ~31 seconds
- Memory usage: O(V + E) per group (only one group in memory at a time)
- Time complexity: O(V × (V + E)) per group where V = vertices, E = edges

## Development

### Project Structure

```
.
├── src/
│   └── routing_cycle_detector/
│       ├── __init__.py
│       ├── cli.py           # Command-line interface
│       ├── processor.py     # File processing logic
│       ├── cycle_detector.py # Cycle detection algorithms
│       └── graph.py         # Graph utilities
├── setup.py
├── README.md
└── Pipfile
```

### Running Tests

```bash
python -m src.routing_cycle_detector.cli test_file.txt
```

Or using the legacy script:

```bash
python my_solution.py test_file.txt
```

## License

MIT License

## Author

Felix (Wizard) Porcelli
