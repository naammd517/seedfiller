"""SeedFiller: Generates realistic test data from a schema and writes it to JSON or CSV."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]