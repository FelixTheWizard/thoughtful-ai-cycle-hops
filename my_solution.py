#!/usr/bin/env python3
"""
Routing Cycle Detector

Finds the longest routing cycle in a large file of routing claims.
Each line format: <source_system>|<destination_system>|<claim_id>|<status_code>
"""

import sys
from collections import defaultdict
from typing import Dict, Set, List, Tuple, Optional


def canonicalize_cycle(cycle: List[str]) -> Tuple[str, ...]:
    """
    Convert a cycle to its canonical representation.
    Rotates the cycle to start with the lexicographically smallest node.
    
    Example: [B, C, A] -> (A, B, C) if A < B < C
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


def find_longest_cycle(graph: Dict[str, Set[str]]) -> int:
    """
    Find the longest simple cycle in a directed graph.
    Checks cycles starting from all nodes to ensure we find the longest.
    
    Args:
        graph: Dictionary mapping source nodes to sets of destination nodes
        
    Returns:
        Length of the longest simple cycle found (0 if no cycles)
    """
    if not graph:
        return 0
    
    longest = 0
    seen_cycles: Set[Tuple[str, ...]] = set()
    
    # Only check nodes that have outgoing edges
    nodes_to_check = set(graph.keys())
    
    def dfs(node: str, visited_in_path: Set[str], path: List[str]) -> None:
        """DFS to find cycles starting from a given node."""
        nonlocal longest
        
        # If we've seen this node in the current path, we found a cycle
        if node in visited_in_path:
            cycle_start = path.index(node)
            cycle = path[cycle_start:] + [node]
            canonical = canonicalize_cycle(cycle)
            
            if canonical not in seen_cycles:
                seen_cycles.add(canonical)
                # Cycle length is number of edges, not nodes
                cycle_length = len(cycle) - 1
                longest = max(longest, cycle_length)
            return
        
        # If node has no outgoing edges, can't form a cycle
        if node not in graph:
            return
        
        visited_in_path.add(node)
        path.append(node)
        
        # Explore all neighbors
        for neighbor in graph[node]:
            dfs(neighbor, visited_in_path, path)
        
        # Backtrack
        path.pop()
        visited_in_path.remove(node)
    
    # Try starting DFS from each node
    for start_node in nodes_to_check:
        if start_node not in graph:
            continue
        visited_in_path: Set[str] = set()
        path: List[str] = []
        dfs(start_node, visited_in_path, path)
    
    return longest


def process_file(filepath: str) -> Tuple[Optional[str], Optional[str], int]:
    """
    Process the input file and find the longest routing cycle.
    
    The file is organized with entries grouped by claim_id (consecutive entries
    share the same claim_id). We process in a streaming fashion: when we encounter
    a new (claim_id, status_code) group, we process the previous group and clear it.
    
    Args:
        filepath: Path to the input file
        
    Returns:
        Tuple of (claim_id, status_code, cycle_length) for the longest cycle
    """
    best_claim_id: Optional[str] = None
    best_status_code: Optional[str] = None
    best_length = 0
    
    current_key: Optional[Tuple[str, str]] = None
    current_graph: Dict[str, Set[str]] = defaultdict(set)
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Parse: source|dest|claim_id|status_code
                parts = line.split('|')
                if len(parts) != 4:
                    continue  # Skip malformed lines
                
                source, dest, claim_id, status_code = parts
                key = (claim_id, status_code)
                
                # If we've moved to a new (claim_id, status_code) group
                if current_key is not None and key != current_key:
                    # Process the previous graph
                    cycle_length = find_longest_cycle(current_graph)
                    if cycle_length > best_length:
                        best_length = cycle_length
                        best_claim_id, best_status_code = current_key
                    
                    # Reset for new group
                    current_graph = defaultdict(set)
                
                # Add edge to current graph
                current_graph[source].add(dest)
                current_key = key
            
            # Process the last group
            if current_key is not None:
                cycle_length = find_longest_cycle(current_graph)
                if cycle_length > best_length:
                    best_length = cycle_length
                    best_claim_id, best_status_code = current_key
    
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error processing file: {e}", file=sys.stderr)
        sys.exit(1)
    
    return best_claim_id, best_status_code, best_length


def main():
    """Main entry point."""
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <input_file>", file=sys.stderr)
        sys.exit(1)
    
    filepath = sys.argv[1]
    claim_id, status_code, length = process_file(filepath)
    
    if claim_id is None or status_code is None:
        # No cycles found
        print("0,0,0")
    else:
        print(f"{claim_id},{status_code},{length}")


if __name__ == "__main__":
    main()
