from pathlib import Path
import os

# Resolve to the course directory: courses/2-phil-cs/2-computability-theory
# __file__ = .../backend/app/config.py; parents[2] -> .../2-computability-theory
CONTENT_DIR = Path(__file__).resolve().parents[2]
MODULE_PATTERN = "module-*.md"

ALLOWED_ORIGINS = [
    o.strip() for o in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",") if o.strip()
]

