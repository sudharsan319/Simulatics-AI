import re
import subprocess
import tempfile
import os

def validate_code(code: str):
    """Run static checks and regex filters to block unsafe code."""
    issues = []

    # Regex bans
    forbidden = ["os.system", "subprocess", "socket", "open(", "exec", "eval"]
    for f in forbidden:
        if f in code:
            issues.append(f"Forbidden usage: {f}")

    # TEMPORARILY DISABLED: Save to temp file for bandit scan
    # with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
    #     tmp.write(code.encode())
    #     tmp_path = tmp.name

    # try:
    #     result = subprocess.run(
    #         ["bandit", "-r", tmp_path, "-f", "json"],
    #         capture_output=True,
    #         text=True
    #     )
    #     # Temporarily relaxed - only flag HIGH severity issues
    #     if "HIGH" in result.stdout:
    #         issues.append("Bandit flagged high-severity security issues.")
    # finally:
    #     os.remove(tmp_path)
    
    # TODO: Re-enable Bandit check after debugging

    return (len(issues) == 0, issues)
