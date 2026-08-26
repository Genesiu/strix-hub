#!/usr/bin/env python3
"""Entry point shortcut for Strix Hub."""
import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from strix_hub.main import main

if __name__ == "__main__":
    main()
