#!/usr/bin/env python3
"""
Fearn IPA Builder

Builds a proper iOS IPA (iPhone Application Archive) from app resources.
An IPA is a ZIP file containing:
  - Payload/ (required) - Contains the .app bundle
  - Symbols/ (optional) - Debug symbols
  - iTunesMetadata.plist (optional) - App metadata
"""

import argparse
import os
import shutil
import subprocess
import zipfile
import sys
import tempfile
from pathlib import Path


def run_command(cmd, verbose=False):
    """Execute a shell command."""
    if verbose:
        print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        raise RuntimeError(f"Command failed: {' '.join(cmd)}")
    return result.stdout

...
