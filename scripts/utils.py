import os
from pathlib import Path

LOGS_DIR = Path("../backend/logs")

def log_message(message: str, filename="sim.log"):
    """Helper for logging simulation steps."""
    LOGS_DIR.mkdir(exist_ok=True)
    with open(LOGS_DIR / filename, "a") as f:
        f.write(message + "\n")
