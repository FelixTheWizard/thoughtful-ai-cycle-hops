"""
Cycle detection algorithms for directed graphs.
"""

from typing import Dict, Set, List


def find_longest_cycle(graph: Dict[str, Set[str]]) -> int:
    """
    Find the longest simple cycle in a directed graph.
    
    Uses depth-first search (DFS) starting from each node to find all cycles.
    Ensures we find the longest cycle by checking cycles starting from all nodes.
    
    Args:
        graph: Dictionary mapping source nodes to sets of destination nodes.
              Represents a directed graph as an adjacency list.
        
    Returns:
        Length of the longest simple cycle found (0 if no cycles exist).
        
    Note:
        - Cycles must be simple (no repeated nodes except start/end)
        - Self-loops (A → A) count as cycle length = 1
        - The algorithm has O(V × (V + E)) time complexity where V = vertices, E = edges
    """
    if not graph:
        return 0
    
    longest = 0
    seen_cycles: Set[tuple] = set()
    
    # Only check nodes that have outgoing edges
    nodes_to_check = set(graph.keys())
    
    def dfs(node: str, visited_in_path: Set[str], path: List[str]) -> None:
        """
        DFS to find cycles starting from a given node.
        
        Uses backtracking to explore all paths and detect cycles.
        When a node is encountered that's already in the current path,
        a cycle is detected.
        """
        nonlocal longest
        
        # If we've seen this node in the current path, we found a cycle
        if node in visited_in_path:
            cycle_start = path.index(node)
            cycle = path[cycle_start:] + [node]
            
            # Canonicalize to avoid counting the same cycle multiple times
            from .graph import canonicalize_cycle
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
        
        # Add node to current path
        visited_in_path.add(node)
        path.append(node)
        
        # Explore all neighbors
        for neighbor in graph[node]:
            dfs(neighbor, visited_in_path, path)
        
        # Backtrack: remove node from path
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
