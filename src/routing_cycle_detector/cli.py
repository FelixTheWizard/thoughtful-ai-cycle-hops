"""
Command-line interface for the routing cycle detector.
"""

import argparse
import sys
from typing import Optional

from .processor import RoutingCycleProcessor


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="Find the longest routing cycle in a file of routing claims.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s input.txt
  %(prog)s --version
  %(prog)s -h

Input Format:
  Each line should be: <source_system>|<destination_system>|<claim_id>|<status_code>
  
Output Format:
  <claim_id>,<status_code>,<cycle_length>
  
  If no cycles are found, outputs: 0,0,0
        """
    )
    
    parser.add_argument(
        'input_file',
        type=str,
        help='Path to the input file containing routing claims'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )
    
    return parser


def main(args: Optional[list] = None) -> int:
    """
    Main entry point for the CLI.
    
    Args:
        args: Optional list of command-line arguments (for testing)
        
    Returns:
        Exit code (0 for success, 1 for error)
    """
    parser = create_parser()
    parsed_args = parser.parse_args(args)
    
    processor = RoutingCycleProcessor()
    
    try:
        claim_id, status_code, length = processor.process_file(parsed_args.input_file)
        
        if claim_id is None or status_code is None:
            # No cycles found
            print("0,0,0")
        else:
            print(f"{claim_id},{status_code},{length}")
        
        return 0
    
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except IOError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted by user", file=sys.stderr)
        return 130
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
