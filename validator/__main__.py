"""
CLI entry point for the validator module.
"""

from .cli import main

if __name__ == "__main__":
    import sys
    sys.exit(main())