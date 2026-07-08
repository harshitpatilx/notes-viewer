from pathlib import Path

# Project root
BASE_DIR = Path(__file__).parent

# Notes folder
NOTES_DIR = BASE_DIR / "notes"

# Supported file types
SUPPORTED_FILES = [".pdf"]

# Default zoom level
DEFAULT_ZOOM = 1.0

# Zoom limits
MIN_ZOOM = 0.5
MAX_ZOOM = 4.0

# Zoom increment
ZOOM_STEP = 0.1