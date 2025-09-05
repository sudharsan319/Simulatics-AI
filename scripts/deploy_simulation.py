import os
import subprocess
from pathlib import Path

SANDBOX_DIR = Path("../sandbox/workspace")

def deploy_code(code: str, filename="generated_node.py"):
    """Save code into sandbox workspace for execution."""
    file_path = SANDBOX_DIR / filename
    with open(file_path, "w") as f:
        f.write(code)
    print(f"[INFO] Code deployed to {file_path}")

if __name__ == "__main__":
    sample_code = "print('Hello from ROS node!')"
    deploy_code(sample_code)
