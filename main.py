"""Simple launcher script to run the package CLI as a standalone script.

Usage (PowerShell):
    python main.py run --help
    python main.py run all --file-id 13... --table-name etl_table
"""

import os
import sys

# make package importable when running from repository root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from etl_julia.cli import app

if __name__ == "__main__":
    # Ensure data directory structure exists in repository root before running
    repo_root = os.path.dirname(__file__)
    data_dir = os.path.join(repo_root, "data")
    raw_dir = os.path.join(data_dir, "raw")
    processed_dir = os.path.join(data_dir, "processed")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(processed_dir, exist_ok=True)

    print(f"Ensured data directories: {data_dir}\n - {raw_dir}\n - {processed_dir}")

    app()
