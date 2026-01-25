"""
File processor for routing cycle detection.
"""

import sys
from collections import defaultdict
from typing import Dict, Set, Tuple, Optional

from .cycle_detector import find_longest_cycle


class RoutingCycleProcessor:
    """
    Processes routing claim files and finds the longest cycle.
    
    The processor streams through the file, building graphs for each
    (claim_id, status_code) group and finding cycles as groups are completed.
    """
    
    def __init__(self):
        self.best_claim_id: Optional[str] = None
        self.best_status_code: Optional[str] = None
        self.best_length = 0
        
    def process_file(self, filepath: str) -> Tuple[Optional[str], Optional[str], int]:
        """
        Process the input file and find the longest routing cycle.
        
        The file is organized with entries grouped by claim_id (consecutive entries
        share the same claim_id). We process in a streaming fashion: when we encounter
        a new (claim_id, status_code) group, we process the previous group and clear it.
        
        Args:
            filepath: Path to the input file
            
        Returns:
            Tuple of (claim_id, status_code, cycle_length) for the longest cycle
            
        Raises:
            FileNotFoundError: If the file doesn't exist
            IOError: If there's an error reading the file
        """
        current_key: Optional[Tuple[str, str]] = None
        current_graph: Dict[str, Set[str]] = defaultdict(set)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    # Parse: source|dest|claim_id|status_code
                    parts = line.split('|')
                    if len(parts) != 4:
                        # Skip malformed lines (could log this in production)
                        continue
                    
                    source, dest, claim_id, status_code = parts
                    key = (claim_id, status_code)
                    
                    # If we've moved to a new (claim_id, status_code) group
                    if current_key is not None and key != current_key:
                        # Process the previous graph
                        cycle_length = find_longest_cycle(current_graph)
                        if cycle_length > self.best_length:
                            self.best_length = cycle_length
                            self.best_claim_id, self.best_status_code = current_key
                        
                        # Reset for new group
                        current_graph = defaultdict(set)
                    
                    # Add edge to current graph
                    current_graph[source].add(dest)
                    current_key = key
                
                # Process the last group
                if current_key is not None:
                    cycle_length = find_longest_cycle(current_graph)
                    if cycle_length > self.best_length:
                        self.best_length = cycle_length
                        self.best_claim_id, self.best_status_code = current_key
        
        except FileNotFoundError:
            raise FileNotFoundError(f"File '{filepath}' not found.")
        except IOError as e:
            raise IOError(f"Error reading file '{filepath}': {e}")
        except Exception as e:
            raise RuntimeError(f"Unexpected error processing file: {e}")
        
        return self.best_claim_id, self.best_status_code, self.best_length
